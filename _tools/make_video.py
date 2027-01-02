#!/usr/bin/env python3
"""Turn an interview question into a vertical short video (1080x1920 MP4).

    python3 _tools/make_video.py kv-cache            # uses _content/videos/kv-cache.md if present
    python3 _tools/make_video.py kv-cache --music path/to/track.mp3
    python3 _tools/make_video.py kv-cache --synth    # add the built-in original synth loop
    python3 _tools/make_video.py kv-cache --voice --synth   # + Kokoro voiceover (free, offline)

Output goes to _videos/<slug>/ (not published; folders starting with _ are skipped by the site):
    <slug>.mp4         silent, for adding music inside TikTok / Instagram / YouTube
    <slug>-voice.mp4   with --voice: narration only, add music in the app
    <slug>-music.mp4   with --music or --synth (narration + ducked music if --voice)

Voiceover needs Kokoro in its own virtual environment (one-time setup):
    python3 -m venv --system-site-packages ~/.venvs/kokoro
    ~/.venvs/kokoro/bin/pip install "kokoro>=0.9" soundfile
Override the location with KOKORO_PY=/path/to/python. Spoken wording can be tuned per video
with say_hook / say_points / say_visual / say_formula / say_end in _content/videos/<slug>.md,
and pronunciation fixes go in the SAY list.

Scenes: hook question -> key points one by one -> a table or code block from the page
-> optional formula -> end card with the site and handle. Rendering uses headless Chrome
for each frame and ffmpeg for the cuts, fades and progress bar.
"""
import argparse
import html
import os
import pathlib
import re
import shutil
import subprocess
import sys
import wave

ROOT = pathlib.Path(__file__).resolve().parent.parent
Q_SRC = ROOT / "_content" / "interview"
V_SRC = ROOT / "_content" / "videos"
OUT = ROOT / "_videos"
W, H, FPS = 1080, 1920, 30
FADE = 0.35
LOUD = "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100"  # typical loudness for TikTok / Reels / Shorts
KOKORO_PY = os.environ.get("KOKORO_PY", str(pathlib.Path.home() / ".venvs/kokoro/bin/python"))
CHROME = shutil.which("google-chrome") or shutil.which("chromium") or "google-chrome"


# ---------- content ----------

def front_matter(text):
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.S)
    if not m:
        return {}, text
    meta, key = {}, None
    for line in m.group(1).splitlines():
        if line.startswith("- ") and key:
            meta.setdefault(key, [])
            if not isinstance(meta[key], list):
                meta[key] = []
            meta[key].append(line[2:].strip())
        elif ":" in line:
            key, _, v = line.partition(":")
            key = key.strip()
            meta[key] = v.strip()
    return meta, m.group(2)


def find_question(slug):
    for p in Q_SRC.glob("*.md"):
        meta, body = front_matter(p.read_text(encoding="utf-8"))
        if meta.get("slug") == slug:
            return meta, body
    sys.exit(f"no interview question with slug {slug!r}")


def tables(body):
    out = []
    for block in re.findall(r"((?:^\|.*\|\s*\n)+)", body + "\n", re.M):
        rows = [r.strip().strip("|").split("|") for r in block.strip().splitlines()]
        rows = [[c.strip() for c in r] for r in rows if not re.match(r"^[\s|:-]+$", "|".join(r))]
        if len(rows) >= 2:
            out.append(rows)
    return out


def code_blocks(body):
    return re.findall(r"```[a-z]*\n(.*?)```", body, re.S)


def auto_points(answer, n=4):
    sents = re.split(r"(?<=[.!?])\s+", answer)
    pts = []
    for s in sents:
        s = s.strip().rstrip(".")
        if len(s) > 95:
            s = s[:92].rsplit(" ", 1)[0] + "…"
        pts.append(s)
        if len(pts) == n:
            break
    return pts


def inline(s):
    s = html.escape(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    return s


# ---------- scenes (HTML) ----------

CSS = """
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700;800&family=Inter:wght@400;500;600;700&display=block');
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;background:#0D1117;color:#E6EDF3;font-family:Inter,sans-serif;overflow:hidden}
body{position:relative}
.grid{position:absolute;inset:0;background-image:linear-gradient(#161B22 2px,transparent 2px),linear-gradient(90deg,#161B22 2px,transparent 2px);background-size:90px 90px;opacity:.55}
.glow{position:absolute;width:1100px;height:1100px;left:-10px;top:300px;background:radial-gradient(circle,rgba(0,212,255,.10),transparent 65%)}
.top{position:absolute;top:150px;left:90px;right:90px;display:flex;justify-content:space-between;align-items:center;font-family:'JetBrains Mono',monospace;font-size:34px;color:#8B949E}
.logo{font-weight:800;color:#E6EDF3}.logo .c{color:#00D4FF}.logo .m{color:#8B949E}
.chip{border:2px solid #30363D;padding:10px 22px;font-size:30px}
.chip.l{color:#F5A623;border-color:#F5A623}
.main{position:absolute;left:90px;right:90px;top:330px;bottom:420px;display:flex;flex-direction:column;justify-content:center}
.label{font-family:'JetBrains Mono',monospace;color:#3FB950;font-size:38px;margin-bottom:40px}
.hook{font-family:'JetBrains Mono',monospace;font-weight:800;font-size:118px;line-height:1.08;letter-spacing:-2px}
.hook .c{color:#00D4FF}
.sub{margin-top:50px;font-size:44px;color:#8B949E;line-height:1.35}
.pts{list-style:none}
.pts li{font-size:54px;line-height:1.3;margin-bottom:46px;padding-left:70px;position:relative;color:#8B949E}
.pts li:before{content:'>';position:absolute;left:0;font-family:'JetBrains Mono',monospace;font-weight:800;color:#30363D}
.pts li.on{color:#E6EDF3}.pts li.on:before{color:#00D4FF}
.pts li.new{color:#fff}.pts li.new:before{color:#F5A623}
.pts li.hide{visibility:hidden}
code{font-family:'JetBrains Mono',monospace;color:#00D4FF;font-size:.9em}
table{border-collapse:collapse;width:100%;font-size:40px}
th{font-family:'JetBrains Mono',monospace;text-align:left;color:#00D4FF;font-size:34px;padding:22px 20px;border-bottom:3px solid #00D4FF}
td{padding:24px 20px;border-bottom:2px solid #30363D;line-height:1.3;vertical-align:top}
td:first-child{font-weight:700;color:#fff}
.title2{font-family:'JetBrains Mono',monospace;font-size:48px;font-weight:700;margin-bottom:46px}
.title2 .c{color:#00D4FF}
pre,.formula{font-family:'JetBrains Mono',monospace;background:#161B22;border:2px solid #30363D;border-left:8px solid #00D4FF;padding:44px 40px;font-size:44px;line-height:1.45;white-space:pre-wrap;color:#E6EDF3}
.note{margin-top:40px;font-family:'JetBrains Mono',monospace;font-size:38px;color:#F5A623}
.end{align-items:center;text-align:center}
.end .big{font-family:'JetBrains Mono',monospace;font-weight:800;font-size:150px;line-height:1.02}
.end .big .c{color:#00D4FF}.end .big .m{color:#8B949E}.end .big .a{color:#F5A623}
.end .l1{margin-top:90px;font-size:56px;line-height:1.35}
.end .url{margin-top:50px;font-family:'JetBrains Mono',monospace;font-size:66px;font-weight:800;color:#00D4FF}
.end .h{margin-top:30px;font-family:'JetBrains Mono',monospace;font-size:44px;color:#8B949E}
"""


def page(inner, meta, show_top=True):
    top = ""
    if show_top:
        top = (f'<div class="top"><span class="logo"><span class="c">&gt;</span>hack<span class="m">w/</span><span class="c">ai</span></span>'
               f'<span><span class="chip">{html.escape(meta["topic"])}</span> <span class="chip l">{html.escape(meta["level"])}</span></span></div>')
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="grid"></div><div class="glow"></div>{top}{inner}</body></html>'


def hook_html(text):
    words = text.split()
    # colour the key term: the last 2 words (or 1 if short)
    k = 2 if len(words) > 3 else 1
    return " ".join(html.escape(w) for w in words[:-k]) + ' <span class="c">' + " ".join(html.escape(w) for w in words[-k:]) + "</span>"


# How words are spoken. Kokoro reads most acronyms letter by letter (GPU, DMA, FP16);
# add entries here for anything it mispronounces or skips. Regex -> replacement.
SAY = [
    (r"hackwithai\.store", "hack with A I dot store"),
    (r"@hackwithai_dev", "at hack with A I dev"),
    (r"\bPCIe\b", "P C I E"),
    (r"\b(\d+)\s*GB\b", r"\1 gigabytes"), (r"\b(\d+)\s*MB\b", r"\1 megabytes"), (r"\b(\d+)\s*KB\b", r"\1 kilobytes"),
    (r"\b(\d+)K\b", r"\1 K"),
    (r"\be\.g\.", "for example"), (r"\bi\.e\.", "that is"), (r"\bvs\.?(?=\s)", "versus"),
    (r"(?<=\w)_(?=\w)", " "), ("×", " times "), ("=", " equals "), ("~", "about "), ("→", ", "), ("·", ","),
    ("&", " and "), (r"\+", " plus "), ("`", ""), (r"\*\*", ""), ("’", "'"),
]


def say(text):
    for pat, rep in SAY:
        text = re.sub(pat, rep, text)
    text = re.sub(r"\s+([,.?!])", r"\1", re.sub(r"\s+", " ", text)).strip()
    return text + "." if text and text[-1] not in ".?!" else text


def scenes(meta, body, script):
    hook = script.get("hook") or meta["title"]
    pts = script.get("points") or auto_points(meta["answer"])
    if isinstance(pts, str):
        pts = [pts]
    out = []
    # 1. hook
    out.append(("hook", 3.2, say(script.get("say_hook") or hook), page(f'<div class="main"><div class="label">// interview question</div>'
                                  f'<div class="hook">{hook_html(hook)}</div>'
                                  f'<div class="sub">Here’s the answer ↓</div></div>', meta)))
    # 2. points, revealed one by one
    for i in range(len(pts)):
        lis = []
        for j, p in enumerate(pts):
            cls = "new" if j == i else ("on" if j < i else "hide")
            lis.append(f'<li class="{cls}">{inline(p)}</li>')
        secs = max(3.2, min(5.0, len(pts[i].split()) * 0.33 + 0.6))
        sp = script.get("say_points")
        line = sp[i] if isinstance(sp, list) and i < len(sp) else pts[i]
        out.append((f"point{i+1}", secs, say(line), page(f'<div class="main"><ul class="pts">{"".join(lis)}</ul></div>', meta)))
    # 3. visual from the page
    vis = script.get("visual", "table 1")
    kind, _, n = vis.partition(" ")
    n = int(n or 1) - 1
    if kind == "table":
        ts = tables(body)
        if len(ts) > n:
            rows = ts[n][:6]
            head = "".join(f"<th>{inline(c)}</th>" for c in rows[0])
            trs = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows[1:])
            heading = ""
            # find the heading just before this table
            pos = [mm.start() for mm in re.finditer(r"((?:^\|.*\|\s*\n)+)", body + "\n", re.M)]
            if n < len(pos):
                before = [h for h in re.finditer(r"^##\s+(.+)$", body, re.M) if h.start() < pos[n]]
                if before:
                    heading = before[-1].group(1)
            out.append(("visual", 6.5, say(script.get("say_visual") or (f"{heading}, at a glance." if heading else "")),
                        page(f'<div class="main"><div class="title2"><span class="c">$</span> {inline(heading)}</div>'
                                            f'<table><tr>{head}</tr>{trs}</table></div>', meta)))
    elif kind == "code":
        cs = code_blocks(body)
        if len(cs) > n:
            out.append(("visual", 6.5, say(script.get("say_visual") or ""), page(f'<div class="main"><pre>{html.escape(cs[n].rstrip())}</pre></div>', meta)))
    # 4. optional formula
    if script.get("formula"):
        note = f'<div class="note">{inline(script["formula_note"])}</div>' if script.get("formula_note") else ""
        spoken = script.get("say_formula") or ("The formula. " + script["formula"] + ". " + script.get("formula_note", ""))
        out.append(("formula", 5.0, say(spoken), page(f'<div class="main"><div class="title2"><span class="c">$</span> the formula</div>'
                                         f'<div class="formula">{inline(script["formula"])}</div>{note}</div>', meta)))
    # 5. end card
    out.append(("end", 4.5, say(script.get("say_end") or "Get the full answer, and hundreds more interview questions, free at hackwithai.store"), page(f'<div class="main end"><div class="big"><span class="c">&gt;</span>hack<br>'
                                 f'<span class="m">w/</span><span class="c">ai</span><span class="a">_</span></div>'
                                 f'<div class="l1">Full answer + hundreds more<br>interview questions, free</div>'
                                 f'<div class="url">hackwithai.store</div><div class="h">@hackwithai_dev</div></div>', meta, show_top=False)))
    return out


# ---------- rendering ----------

def render_png(html_doc, path):
    src = path.with_suffix(".html")
    src.write_text(html_doc, encoding="utf-8")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size={W},{H}",
                    "--virtual-time-budget=6000", f"--screenshot={path}", src.as_uri()],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def synth_loop(path, seconds, bpm=112):
    """An original, royalty-free electronic loop: kick, hats, bass arpeggio and a soft pad."""
    import numpy as np
    sr = 44100
    n = int(seconds * sr)
    t = np.arange(n) / sr
    beat = 60 / bpm
    out = np.zeros(n)
    # kick on every beat
    for b in np.arange(0, seconds, beat):
        i = int(b * sr); L = min(int(0.35 * sr), n - i)
        if L <= 0: continue
        tt = np.arange(L) / sr
        f = 50 + 90 * np.exp(-tt * 30)
        out[i:i + L] += 0.55 * np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-tt * 9)
    # hats on off-beats
    rng = np.random.default_rng(7)
    for b in np.arange(beat / 2, seconds, beat):
        i = int(b * sr); L = min(int(0.05 * sr), n - i)
        if L <= 0: continue
        out[i:i + L] += 0.08 * rng.standard_normal(L) * np.exp(-np.arange(L) / sr * 80)
    # bass arpeggio, 16th notes, Am - F - C - G
    roots = [55.0, 43.65, 65.41, 49.0]
    step = beat / 4
    for k, s in enumerate(np.arange(0, seconds, step)):
        bar = int(s / (beat * 4)) % 4
        f = roots[bar] * [1, 2, 1.5, 2][k % 4]
        i = int(s * sr); L = min(int(step * sr * 0.9), n - i)
        if L <= 0: continue
        tt = np.arange(L) / sr
        saw = 2 * ((tt * f) % 1) - 1
        out[i:i + L] += 0.12 * saw * np.exp(-tt * 14)
    # pad: soft chord per bar
    chords = [[220, 261.6, 329.6], [174.6, 220, 261.6], [261.6, 329.6, 392], [196, 246.9, 293.7]]
    for s in np.arange(0, seconds, beat * 4):
        bar = int(s / (beat * 4)) % 4
        i = int(s * sr); L = min(int(beat * 4 * sr), n - i)
        tt = np.arange(L) / sr
        env = np.minimum(1, tt / 0.6) * np.minimum(1, (L / sr - tt) / 0.6)
        for f in chords[bar]:
            out[i:i + L] += 0.035 * np.sin(2 * np.pi * f * tt) * env
    fade = np.minimum(1, np.minimum(t / 1.0, (seconds - t) / 1.5))
    out = np.tanh(out * 1.2) * fade * 0.8
    data = (out * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(data.tobytes())


def read_wav(path):
    import numpy as np
    with wave.open(str(path)) as w:
        return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768, w.getframerate()


def write_wav(path, data, sr):
    import numpy as np
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(data, -1, 1) * 32767).astype(np.int16).tobytes())


def narrate(sc, voice, speed, folder):
    """Speak each scene's line with Kokoro; return {scene name: wav path}."""
    import json
    lines = [[name, text] for name, _, text, _ in sc if text]
    if folder.exists():
        shutil.rmtree(folder)
    if not pathlib.Path(KOKORO_PY).exists():
        sys.exit(f"Kokoro not found at {KOKORO_PY}. Set KOKORO_PY or see _tools/tts.py.")
    subprocess.run([KOKORO_PY, str(ROOT / "_tools" / "tts.py"), voice, str(speed), str(folder)],
                   input=json.dumps(lines), text=True, check=True, stdout=subprocess.DEVNULL)
    return {name: folder / f"{name}.wav" for name, _ in lines}


def build(slug, music=None, synth=False, voice=None, speed=1.1):
    import numpy as np
    meta, body = find_question(slug)
    sp = V_SRC / f"{slug}.md"
    script = front_matter(sp.read_text(encoding="utf-8"))[0] if sp.exists() else {}
    base = OUT / slug
    work = base / "frames"
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    sc = scenes(meta, body, script)
    # voiceover first, so each scene can stay up as long as its line takes to say
    clips = {}
    if voice:
        clips = narrate(sc, voice, speed, base / "voice")
        timed = []
        for name, secs, text, doc in sc:
            if name in clips:
                a, sr = read_wav(clips[name])
                lead = 0.25 if name == "hook" else 0.2 + FADE
                floor = {"visual": 5.5, "formula": 4.5, "end": 4.0}.get(name, 2.6)  # time to read tables
                secs = max(floor, lead + len(a) / sr + 0.45)
            timed.append((name, secs, text, doc))
        sc = timed
    for i, (name, _, _, doc) in enumerate(sc):
        render_png(doc, work / f"{i:02d}-{name}.png")
    # ffmpeg: one input per scene, crossfade chain, progress bar
    args = ["ffmpeg", "-y", "-loglevel", "error"]
    for i, (name, secs, _, _) in enumerate(sc):
        args += ["-loop", "1", "-t", f"{secs + FADE:.2f}", "-framerate", str(FPS), "-i", str(work / f"{i:02d}-{name}.png")]
    total = sum(s for _, s, _, _ in sc) + FADE
    fc, prev, offset, starts = [], "0:v", 0.0, [0.0]
    for i in range(1, len(sc)):
        offset += sc[i - 1][1]
        starts.append(offset)
        kind = "fade" if sc[i][0].startswith("point") and sc[i - 1][0].startswith("point") else "smoothup"
        fc.append(f"[{prev}][{i}:v]xfade=transition={kind}:duration={FADE}:offset={offset:.2f}[v{i}]")
        prev = f"v{i}"
    fc.append(f"[{prev}]format=yuv420p,drawbox=x=0:y=0:w='iw*t/{total:.2f}':h=10:color=0x00D4FF@0.9:t=fill[out]")
    silent = base / f"{slug}.mp4"
    subprocess.run(args + ["-filter_complex", ";".join(fc), "-map", "[out]", "-r", str(FPS),
                           "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-movflags", "+faststart",
                           "-t", f"{total:.2f}", str(silent)], check=True)
    result = [silent]
    aac = ["-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.2f}"]
    vtrack = None
    if clips:
        sr = 24000
        track = np.zeros(int((total + 1) * sr), dtype=np.float32)
        for (name, _, _, _), st in zip(sc, starts):
            if name in clips:
                a, _ = read_wav(clips[name])
                i = int((st + (0.25 if name == "hook" else 0.2 + FADE)) * sr)
                track[i:i + len(a)] += a
        vtrack = base / "voice.wav"
        write_wav(vtrack, track / max(0.01, np.abs(track).max()) * 0.9, sr)
        withv = base / f"{slug}-voice.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(silent), "-i", str(vtrack),
                        "-filter_complex", f"[1:a]aresample=44100,{LOUD}[a]"] + aac + [str(withv)], check=True)
        result.append(withv)
    if synth and not music:
        music = base / "synth.wav"
        synth_loop(music, total)
    if music:
        withm = base / f"{slug}-music.mp4"
        mus = f"[1:a]aresample=44100,atrim=0:{total:.2f},afade=t=out:st={max(0, total - 1.5):.2f}:d=1.5"
        if vtrack:
            # music sits under the voice and ducks further while it speaks
            f = (f"{mus},volume=0.35[m];[2:a]aresample=44100,asplit=2[v1][v2];"
                 f"[m][v1]sidechaincompress=threshold=0.02:ratio=6:attack=15:release=350[md];"
                 f"[md][v2]amix=inputs=2:normalize=0,{LOUD}[a]")
            inputs = ["-i", str(music), "-i", str(vtrack)]
        else:
            f, inputs = f"{mus},volume=0.9[a]", ["-i", str(music)]
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(silent)] + inputs +
                       ["-filter_complex", f] + aac + [str(withm)], check=True)
        result.append(withm)
    print(f"{slug}: {len(sc)} scenes, {total:.1f}s" + (f", voice {voice}" if voice else ""))
    for r in result:
        print("  ", r.relative_to(ROOT))
    return result


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("slugs", nargs="+")
    ap.add_argument("--music", help="audio file you have the rights to use")
    ap.add_argument("--synth", action="store_true", help="add the built-in original synth loop")
    ap.add_argument("--voice", nargs="?", const="af_heart", metavar="NAME",
                    help="add a Kokoro voiceover (default voice af_heart; e.g. am_michael, bf_emma)")
    ap.add_argument("--speed", type=float, default=1.1, help="voice speed (default 1.1)")
    a = ap.parse_args()
    for s in a.slugs:
        build(s, a.music, a.synth, a.voice, a.speed)
