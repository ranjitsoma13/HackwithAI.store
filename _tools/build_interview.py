#!/usr/bin/env python3
"""Generate the interview-question pages from _content/interview/*.md.

Each source file has front matter:
  title:       the question (also the page <h1>)
  slug:        URL slug -> /interview/<slug>/
  topic:       one of TOPICS below
  level:       Junior | Mid | Senior
  description: meta description for search results (~150 chars)
  answer:      one- or two-sentence short answer shown at the top
  field_note:  optional, your own war story; shown only when filled in

Writes interview/<slug>/index.html, interview/index.html and refreshes sitemap.xml.
Usage: python3 _tools/build_interview.py      (needs: pip install markdown)
"""
import datetime
import html
import json
import pathlib
import re
import shutil
import sys

import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "_content" / "interview"
OUT = ROOT / "interview"
SITE = "https://hackwithai.store"
TOPICS = ["PCIe & DMA", "Linux device drivers", "Interrupts & concurrency", "Embedded C", "RTOS"]
LEVELS = {"Junior": 0, "Mid": 1, "Senior": 2}
TODAY = datetime.date.today().isoformat()

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' "
           "height='32' rx='6' fill='%230D1117'/%3E%3Ctext x='4' y='23' font-family='monospace' font-size='18' "
           "font-weight='700' fill='%2300D4FF'%3E%3E_%3C/text%3E%3C/svg%3E")

CSS = """
:root { --bg:#0D1117; --bg2:#161B22; --bg3:#21262D; --cyan:#00D4FF; --amber:#F5A623; --green:#3FB950;
        --text:#E6EDF3; --muted:#8B949E; --border:#30363D; --red:#F85149; }
*, *::before, *::after { box-sizing:border-box; margin:0; padding:0; }
body { background:var(--bg); color:var(--text); font-family:'Inter',system-ui,sans-serif; line-height:1.75; }
a { color:var(--cyan); }
nav { display:flex; justify-content:space-between; align-items:center; gap:1rem; padding:1.1rem 1rem;
      border-bottom:1px solid var(--border); flex-wrap:wrap; }
nav .logo { font-family:'JetBrains Mono',monospace; font-weight:700; color:var(--cyan); text-decoration:none; }
nav .logo span { color:var(--text); }
nav ul { display:flex; gap:1.25rem; list-style:none; align-items:center; font-size:.85rem; flex-wrap:wrap; }
nav ul a { color:var(--muted); text-decoration:none; }
nav ul a:hover, nav ul a[aria-current] { color:var(--text); }
nav ul a.cta { color:var(--bg); background:var(--cyan); padding:.35rem .8rem; font-weight:600; }
main { max-width:760px; margin:0 auto; padding:2.5rem 1rem 4rem; }
.crumbs { font-family:'JetBrains Mono',monospace; font-size:.75rem; color:var(--muted); margin-bottom:1.25rem; }
.crumbs a { color:var(--muted); text-decoration:none; } .crumbs a:hover { color:var(--cyan); }
h1 { font-family:'JetBrains Mono',monospace; font-size:clamp(1.4rem,4.5vw,2rem); line-height:1.25; margin-bottom:1rem; }
.chips { display:flex; gap:.5rem; flex-wrap:wrap; margin-bottom:1.75rem; }
.chip { font-family:'JetBrains Mono',monospace; font-size:.68rem; padding:.15rem .55rem; border:1px solid var(--border); color:var(--muted); }
.chip.level { color:var(--amber); border-color:rgba(245,166,35,.4); }
.card { background:var(--bg2); border:1px solid var(--border); padding:1.1rem 1.25rem; margin-bottom:2rem; }
.card .label { font-family:'JetBrains Mono',monospace; font-size:.7rem; color:var(--green); display:block; margin-bottom:.35rem; }
.card.short { border-left:3px solid var(--cyan); }
.card.field { border-left:3px solid var(--amber); }
.card.field .label { color:var(--amber); }
.card p { margin:0; }
article h2 { font-family:'JetBrains Mono',monospace; font-size:1.1rem; margin:2.25rem 0 .75rem; }
article h3 { font-size:1rem; margin:1.5rem 0 .5rem; }
article p, article li { color:#C9D1D9; }
article p { margin-bottom:1rem; }
article ul, article ol { margin:0 0 1rem 1.4rem; }
article li { margin-bottom:.35rem; }
article strong { color:var(--text); }
article code { font-variant-ligatures:none; font-family:'JetBrains Mono',monospace; font-size:.85em; background:var(--bg3); padding:.05rem .3rem; }
article pre { background:var(--bg2); border:1px solid var(--border); border-left:3px solid var(--cyan); padding:1rem 1.1rem;
              overflow-x:auto; margin:0 0 1.25rem; line-height:1.55; }
article pre code { background:none; padding:0; font-size:.8rem; }
article table { border-collapse:collapse; width:100%; margin:0 0 1.25rem; font-size:.85rem; display:block; overflow-x:auto; }
article th, article td { border:1px solid var(--border); padding:.45rem .65rem; text-align:left; vertical-align:top; }
article th { background:var(--bg2); font-family:'JetBrains Mono',monospace; font-size:.75rem; }
.related { margin-top:3rem; }
.related h2, .signup h2 { font-family:'JetBrains Mono',monospace; font-size:1rem; margin-bottom:.75rem; }
.related ul { list-style:none; }
.related li { border-top:1px solid var(--border); }
.related li a { display:block; padding:.6rem 0; color:var(--text); text-decoration:none; }
.related li a:hover { color:var(--cyan); }
.signup { margin-top:3rem; background:var(--bg2); border:1px solid var(--border); padding:1.5rem 1.25rem; }
.signup p { color:var(--muted); margin-bottom:1rem; font-size:.9rem; }
.signup form { display:flex; gap:.5rem; flex-wrap:wrap; }
.signup input { flex:1 1 220px; background:var(--bg); border:1px solid var(--border); color:var(--text);
                font-family:'JetBrains Mono',monospace; font-size:.85rem; padding:.6rem .8rem; }
.signup input:focus { outline:none; border-color:var(--cyan); }
.signup button { font-family:'JetBrains Mono',monospace; font-weight:700; font-size:.8rem; background:var(--cyan);
                 color:var(--bg); border:0; padding:.6rem 1.1rem; cursor:pointer; }
.signup button:disabled { opacity:.6; }
.signup .msg { margin:.75rem 0 0; font-family:'JetBrains Mono',monospace; font-size:.78rem; min-height:1em; }
.signup .msg.ok { color:var(--green); } .signup .msg.err { color:var(--red); }
.topic { margin-top:2.5rem; }
.topic h2 { font-family:'JetBrains Mono',monospace; font-size:1.05rem; margin-bottom:.5rem; }
.topic h2 .prompt { color:var(--muted); font-weight:400; }
.qlist { list-style:none; }
.qlist li { border-top:1px solid var(--border); }
.qlist a { display:block; padding:.85rem 0; text-decoration:none; }
.qlist .q { color:var(--text); font-weight:600; display:block; }
.qlist a:hover .q { color:var(--cyan); }
.qlist .a { color:var(--muted); font-size:.85rem; display:block; margin-top:.2rem; }
.qlist .lvl { font-family:'JetBrains Mono',monospace; font-size:.65rem; color:var(--amber); margin-left:.5rem; font-weight:400; }
.intro { color:var(--muted); }
footer { text-align:center; font-family:'JetBrains Mono',monospace; font-size:.72rem; color:var(--muted);
         padding:2rem 1rem; border-top:1px solid var(--border); }
footer a { color:var(--muted); }
"""

SIGNUP = """
<section class="signup" id="signup">
  <h2>$ subscribe --weekly-bug</h2>
  <p>One real embedded or kernel bug every week, with the answer the week after. Good interview practice, and free.</p>
  <form id="signup-form" novalidate>
    <input id="signup-email" type="email" autocomplete="email" placeholder="your@email.com" aria-label="Email address" required />
    <button type="submit">Send me the bug</button>
  </form>
  <p class="msg" id="signup-msg" role="status" aria-live="polite"></p>
</section>
<script>
(function () {
  const ACTION = 'https://app.kit.com/forms/10262468/subscriptions';
  const form = document.getElementById('signup-form'), input = document.getElementById('signup-email'),
        msg = document.getElementById('signup-msg');
  const say = (t, c) => { msg.textContent = t; msg.className = 'msg ' + c; };
  form.addEventListener('submit', async e => {
    e.preventDefault();
    const email = input.value.trim();
    if (!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(email)) return say('Please enter a valid email address.', 'err');
    const btn = form.querySelector('button'); btn.disabled = true;
    try {
      const body = new FormData(); body.append('email', email); body.append('email_address', email);
      await fetch(ACTION, { method: 'POST', body, mode: 'no-cors' });
      say("✓ You're on the list. Check your inbox to confirm.", 'ok'); form.reset();
      if (window.goatcounter && window.goatcounter.count)
        window.goatcounter.count({ path: 'waitlist-signup-interview', event: true });
    } catch (err) { say('Something went wrong, please try again.', 'err'); }
    finally { btn.disabled = false; }
  });
})();
</script>
"""


def esc(s):
    return html.escape(s, quote=True)


def page(title, description, path, body, jsonld):
    url = SITE + path
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}" />
  <link rel="canonical" href="{url}" />
  <meta name="theme-color" content="#0D1117" />
  <meta property="og:type" content="article" />
  <meta property="og:site_name" content="HackWithAI" />
  <meta property="og:url" content="{url}" />
  <meta property="og:title" content="{esc(title)}" />
  <meta property="og:description" content="{esc(description)}" />
  <meta name="twitter:card" content="summary" />
  <link rel="icon" href="{FAVICON}" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet" />
  <style>{CSS}</style>
  <script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>
</head>
<body>
<nav>
  <a class="logo" href="/">hack<span>with</span>ai</a>
  <ul>
    <li><a href="/interview/"{' aria-current="page"' if path == '/interview/' else ''}>Interview Qs</a></li>
    <li><a href="/#packs">Prompt Packs</a></li>
    <li><a href="/#predict">Predict the Bug</a></li>
    <li><a class="cta" href="#signup">Weekly bug</a></li>
  </ul>
</nav>
<main>
{body}
</main>
<footer><a href="/">hackwithai.store</a> · <a href="/interview/">interview questions</a> · built by an engineer · Bay Area</footer>
<script data-goatcounter="https://hackwithai.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</body>
</html>
"""


def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p}
                                for i, (n, p) in enumerate(items)]}


def parse(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        sys.exit(f"{path.name}: missing front matter")
    meta = {}
    for line in m.group(1).splitlines():
        if ": " in line or line.endswith(":"):
            k, _, v = line.partition(":")
            meta[k.strip()] = v.strip()
    for k in ("title", "slug", "topic", "level", "description", "answer"):
        if not meta.get(k):
            sys.exit(f"{path.name}: missing '{k}'")
    if meta["topic"] not in TOPICS:
        sys.exit(f"{path.name}: unknown topic {meta['topic']!r}")
    if meta["level"] not in LEVELS:
        sys.exit(f"{path.name}: unknown level {meta['level']!r}")
    meta["body"] = m.group(2)
    meta["order"] = path.name
    return meta


def build_question(q, all_qs):
    path = f"/interview/{q['slug']}/"
    content = markdown.markdown(q["body"], extensions=["fenced_code", "tables"])
    field = ""
    if q.get("field_note"):
        field = (f'<div class="card field"><span class="label">// from the field</span>'
                 f'<p>{esc(q["field_note"])}</p></div>')
    related = [r for r in all_qs if r["topic"] == q["topic"] and r is not q]
    related += [r for r in all_qs if r["topic"] != q["topic"]][: max(0, 4 - len(related))]
    rel = "".join(f'<li><a href="/interview/{r["slug"]}/">{esc(r["title"])}</a></li>' for r in related[:5])
    body = f"""<div class="crumbs"><a href="/">home</a> / <a href="/interview/">interview</a> / {esc(q['topic'].lower())}</div>
<article>
  <h1>{esc(q['title'])}</h1>
  <div class="chips"><span class="chip">{esc(q['topic'])}</span><span class="chip level">{esc(q['level'])}</span></div>
  <div class="card short"><span class="label">// short answer</span><p>{esc(q['answer'])}</p></div>
  {content}
  {field}
</article>
<section class="related"><h2>$ ls ../related/</h2><ul>{rel}</ul></section>
{SIGNUP}"""
    ld = [crumbs_ld([("Home", "/"), ("Interview questions", "/interview/"), (q["title"], path)]),
          {"@context": "https://schema.org", "@type": "Article", "headline": q["title"][:110],
           "description": q["description"], "dateModified": TODAY, "mainEntityOfPage": SITE + path,
           "author": {"@type": "Person", "name": "HackWithAI"}}]
    title = f"{q['title']} | Embedded Interview Questions"
    return path, page(title, q["description"], path, body, ld)


def build_index(qs):
    groups = []
    for t in TOPICS:
        items = [q for q in qs if q["topic"] == t]
        if not items:
            continue
        lis = "".join(
            f'<li><a href="/interview/{q["slug"]}/"><span class="q">{esc(q["title"])}'
            f'<span class="lvl">{esc(q["level"].lower())}</span></span><span class="a">{esc(q["answer"])}</span></a></li>'
            for q in items)
        groups.append(f'<section class="topic"><h2><span class="prompt">$ cd</span> {esc(t)}</h2><ul class="qlist">{lis}</ul></section>')
    body = f"""<div class="crumbs"><a href="/">home</a> / interview</div>
<h1>Embedded &amp; Linux kernel interview questions</h1>
<p class="intro">{len(qs)} questions that come up in embedded, firmware and Linux driver interviews, answered the way a senior
engineer would answer them: what actually happens in the hardware, the code, and the follow-ups interviewers ask next.</p>
{''.join(groups)}
{SIGNUP}"""
    ld = [crumbs_ld([("Home", "/"), ("Interview questions", "/interview/")]),
          {"@context": "https://schema.org", "@type": "ItemList",
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/interview/{q['slug']}/",
                                "name": q["title"]} for i, q in enumerate(qs)]}]
    desc = ("Embedded systems and Linux kernel interview questions with detailed answers: PCIe, DMA, device drivers, "
            "interrupts, memory barriers, embedded C and RTOS.")
    return page("Embedded & Linux Kernel Interview Questions (with Answers) | HackWithAI", desc, "/interview/", body, ld)


def write_sitemap(paths):
    urls = [("/", "weekly"), ("/interview/", "weekly")] + [(p, "monthly") for p in paths]
    entries = "".join(f"  <url>\n    <loc>{SITE}{p}</loc>\n    <lastmod>{TODAY}</lastmod>\n"
                      f"    <changefreq>{f}</changefreq>\n  </url>\n" for p, f in urls)
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                                      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                      f"{entries}</urlset>\n", encoding="utf-8")


def main():
    qs = [parse(p) for p in sorted(SRC.glob("*.md"))]
    slugs = [q["slug"] for q in qs]
    if len(slugs) != len(set(slugs)):
        sys.exit("duplicate slug")
    qs.sort(key=lambda q: (TOPICS.index(q["topic"]), LEVELS[q["level"]], q["order"]))
    if OUT.exists():
        shutil.rmtree(OUT)
    paths = []
    for q in qs:
        path, doc = build_question(q, qs)
        d = ROOT / path.strip("/")
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(doc, encoding="utf-8")
        paths.append(path)
    (OUT / "index.html").write_text(build_index(qs), encoding="utf-8")
    write_sitemap(paths)
    print(f"built {len(qs)} questions -> interview/, sitemap.xml updated")


if __name__ == "__main__":
    main()
