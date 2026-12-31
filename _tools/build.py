#!/usr/bin/env python3
"""Build the generated parts of hackwithai.store.

1. Interview questions: _content/interview/*.md -> interview/<slug>/index.html + interview/index.html
2. Weekly challenges:   _content/challenges/week-NN.md
     - the highest week is "this week": rendered into index.html between the CHALLENGE markers
     - earlier weeks get an archive page with the answer: challenges/week-N/index.html
     - the previous week's answer is rendered into welcome.html between the LAST-ANSWER markers
     - challenges/index.html lists them all
3. sitemap.xml

Usage: python3 _tools/build.py      (needs: pip install markdown)

Interview question front matter:
  title:       the question (also the page <h1>)
  slug:        URL slug -> /interview/<slug>/
  topic:       one of TOPICS below
  level:       Junior | Mid | Senior
  description: meta description for search results (~150 chars)
  answer:      one- or two-sentence short answer shown at the top
  field_note:  optional, your own war story; shown only when filled in

Challenge front matter (body = one ```c block, then a line "<!-- answer -->", then the write-up):
  week, title, topic, description, date (YYYY-MM-DD, optional)
  A, B, C, D:  the four options
  correct:     A | B | C | D
  verdict:     two or three sentences shown when someone picks an answer on the homepage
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
EMBEDDED_TOPICS = ["PCIe & DMA", "Linux device drivers", "Interrupts & concurrency", "Embedded C", "RTOS"]
TECH_TOPICS = ["Computer hardware", "GPUs & NVIDIA", "AI & machine learning", "Semiconductors & chipmaking",
               "Interconnects & networking", "Emerging tech"]
TOPICS = EMBEDDED_TOPICS + TECH_TOPICS


TOPIC_BLURB = {
    "PCIe & DMA": "Link training, TLPs, flow control, BARs, MSI-X, AER, DMA and the Linux PCI driver model.",
    "Linux device drivers": "Kernel memory, managed resources, locking and how drivers are really written.",
    "Interrupts & concurrency": "Top and bottom halves, latency, edge vs level, spinlocks and mutexes.",
    "Embedded C": "volatile, padding, endianness, integer promotion and other C traps.",
    "RTOS": "Scheduling, priority inversion and real-time design.",
    "Computer hardware": "CPUs, motherboards, DDR5, NVMe SSDs, ARM vs x86 and data center servers.",
    "GPUs & NVIDIA": "GPU architecture, CUDA, Tensor Cores, Blackwell, Rubin, H100 to GB200, RTX 50.",
    "AI & machine learning": "LLMs, transformers, training vs inference, NPUs, AI chips, agentic AI.",
    "Semiconductors & chipmaking": "TSMC 2nm, process nodes, EUV, chiplets, CoWoS, HBM4, silicon photonics.",
    "Interconnects & networking": "PCIe 6.0, NVLink, CXL, NVMe, InfiniBand vs Ethernet, 800G, Thunderbolt 5.",
    "Emerging tech": "Quantum, photonic and neuromorphic computing, RISC-V, liquid cooling, HPC, edge.",
}


def topic_id(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")
LEVELS = {"Junior": 0, "Mid": 1, "Senior": 2}
TODAY = datetime.date.today().isoformat()
CH_SRC = ROOT / "_content" / "challenges"
CH_OUT = ROOT / "challenges"
PR_SRC = ROOT / "_content" / "prompts"
PR_OUT = ROOT / "prompts"
PACK_ORDER = ["pcie-dma", "gpio-irq", "linux-kernel", "linux-setup", "c-code-review", "tech-writing", "ai-chef", "prompt-eng"]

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
pre .comment { color:var(--muted); } pre .keyword { color:#FF7B72; } pre .fn { color:#D2A8FF; } pre .str { color:#A5D6FF; }
.opts { list-style:none; margin:0 0 1.25rem; padding:0; }
.opts li { border:1px solid var(--border); padding:.55rem .8rem; margin-bottom:.5rem; font-family:'JetBrains Mono',monospace; font-size:.82rem; color:#C9D1D9; overflow-wrap:anywhere; }
details.reveal { border:1px solid var(--border); background:var(--bg2); padding:1rem 1.25rem; margin-bottom:2rem; }
details.reveal summary { cursor:pointer; font-family:'JetBrains Mono',monospace; font-size:.85rem; color:var(--cyan); }
details.reveal[open] summary { margin-bottom:1rem; }
details.reveal .correct { color:var(--green); font-weight:600; }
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
.search { width:100%; margin:1.5rem 0 .5rem; background:var(--bg2); border:1px solid var(--border); color:var(--text);
          font-family:'JetBrains Mono',monospace; font-size:.9rem; padding:.75rem .9rem; }
.search:focus { outline:none; border-color:var(--cyan); }
.results { list-style:none; margin-bottom:1rem; }
.results li { border-top:1px solid var(--border); }
.results a { display:block; padding:.6rem 0; color:var(--text); text-decoration:none; }
.results a:hover { color:var(--cyan); }
.results .t { font-family:'JetBrains Mono',monospace; font-size:.68rem; color:var(--muted); margin-left:.5rem; }
.results .none { color:var(--muted); padding:.6rem 0; font-size:.9rem; }
.tgrid { display:grid; grid-template-columns:repeat(auto-fill,minmax(220px,1fr)); gap:1px; padding:1px; margin:1.5rem 0 2rem; }
.tgrid .tcard { outline:1px solid var(--border); }
.tcard { background:var(--bg2); padding:1rem 1.1rem; text-decoration:none; display:flex; flex-direction:column; gap:.35rem; }
.tcard:hover { background:var(--bg3); }
.tcard .n { font-family:'JetBrains Mono',monospace; font-weight:700; color:var(--text); font-size:.92rem; }
.tcard .c { font-family:'JetBrains Mono',monospace; font-size:.68rem; color:var(--amber); }
.tcard .b { color:var(--muted); font-size:.8rem; line-height:1.5; }
.tgroup { font-family:'JetBrains Mono',monospace; font-size:.75rem; color:var(--muted); margin:2rem 0 0; }
.lvlh { font-family:'JetBrains Mono',monospace; font-size:.85rem; color:var(--amber); margin:2rem 0 .25rem; }
.qlist.compact a { padding:.55rem 0; }
.qlist.compact .q { font-weight:500; }
.chiprow { display:flex; flex-wrap:wrap; gap:.4rem; margin-top:.75rem; }
.chiprow a { font-family:'JetBrains Mono',monospace; font-size:.7rem; border:1px solid var(--border); color:var(--muted);
             padding:.2rem .6rem; text-decoration:none; }
.chiprow a:hover { color:var(--cyan); border-color:var(--cyan); }
footer { text-align:center; font-family:'JetBrains Mono',monospace; font-size:.72rem; color:var(--muted);
         padding:2rem 1rem; border-top:1px solid var(--border); }
footer a { color:var(--muted); }
article pre { position:relative; }
.copy { position:absolute; top:.5rem; right:.5rem; font-family:'JetBrains Mono',monospace; font-size:.68rem;
        background:var(--bg3); color:var(--muted); border:1px solid var(--border); padding:.15rem .55rem; cursor:pointer; }
.copy:hover { color:var(--cyan); border-color:var(--cyan); }
article pre.has-copy { padding-top:2.25rem; white-space:pre-wrap; word-break:break-word; }
.card.howto ol { margin:.25rem 0 0 1.2rem; color:#C9D1D9; font-size:.9rem; }
.card.howto li { margin-bottom:.25rem; }
.toc li { color:var(--muted); font-size:.88rem; }
.toc em { color:var(--green); font-style:normal; }
div.topics { margin:1.25rem 0 0; font-family:'JetBrains Mono',monospace; font-size:.8rem; line-height:2; color:var(--muted); }
div.topics a { color:var(--cyan); white-space:nowrap; text-decoration:none; }
div.topics a:hover { text-decoration:underline; }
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
    <li><a href="/prompts/"{' aria-current="page"' if path.startswith('/prompts/') else ''}>Prompt Packs</a></li>
    <li><a href="/#predict">Predict the Bug</a></li>
    <li><a class="cta" href="#signup">Weekly bug</a></li>
  </ul>
</nav>
<main>
{body}
</main>
<footer><a href="/">hackwithai.store</a> · <a href="/interview/">interview questions</a> · <a href="/prompts/">free prompts</a> · <a href="/challenges/">past challenges</a> · built by an engineer · Bay Area</footer>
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
    body = f"""<div class="crumbs"><a href="/">home</a> / <a href="/interview/">interview</a> / <a href="/interview/{topic_id(q['topic'])}/">{esc(q['topic'].lower())}</a></div>
<article>
  <h1>{esc(q['title'])}</h1>
  <div class="chips"><span class="chip">{esc(q['topic'])}</span><span class="chip level">{esc(q['level'])}</span></div>
  <div class="card short"><span class="label">// short answer</span><p>{esc(q['answer'])}</p></div>
  {content}
  {field}
</article>
<section class="related"><h2>$ ls ../related/</h2><ul>{rel}</ul></section>
{SIGNUP}"""
    ld = [crumbs_ld([("Home", "/"), ("Interview questions", "/interview/"),
                     (q["topic"], f"/interview/{topic_id(q['topic'])}/"), (q["title"], path)]),
          {"@context": "https://schema.org", "@type": "Article", "headline": q["title"][:110],
           "description": q["description"], "dateModified": TODAY, "mainEntityOfPage": SITE + path,
           "author": {"@type": "Person", "name": "HackWithAI"}}]
    suffix = "Embedded Interview Questions" if q["topic"] in EMBEDDED_TOPICS else "Tech Interview Questions"
    title = f"{q['title']} | {suffix}"
    return path, page(title, q["description"], path, body, ld)


def topic_cards(qs):
    cards = {}
    for t in TOPICS:
        n = sum(1 for q in qs if q["topic"] == t)
        if n:
            cards[t] = (f'<a class="tcard" href="/interview/{topic_id(t)}/"><span class="n">{esc(t)}</span>'
                        f'<span class="c">{n} questions</span><span class="b">{esc(TOPIC_BLURB[t])}</span></a>')
    emb = "".join(cards[t] for t in EMBEDDED_TOPICS if t in cards)
    tech = "".join(cards[t] for t in TECH_TOPICS if t in cards)
    return emb, tech


SEARCH_JS = """<script>
(function () {
  const box = document.getElementById('qsearch'), out = document.getElementById('qresults');
  const data = JSON.parse(document.getElementById('qdata').textContent);
  function run() {
    const words = box.value.toLowerCase().split(/\\s+/).filter(Boolean);
    if (!words.length) { out.innerHTML = ''; return; }
    const hits = data.filter(d => words.every(w => d.k.includes(w))).slice(0, 25);
    out.innerHTML = hits.length ? hits.map(d => '<li><a href="/interview/' + d.s + '/">' + d.t +
      '<span class="t">' + d.g + '</span></a></li>').join('') : '<li class="none">No matches. Try another word.</li>';
  }
  box.addEventListener('input', run);
  const q = new URLSearchParams(location.search).get('q');
  if (q) { box.value = q; run(); }
})();
</script>"""


def build_index(qs):
    emb, tech = topic_cards(qs)
    data = [{"t": esc(q["title"]), "s": q["slug"], "g": esc(q["topic"]),
             "k": (q["title"] + " " + q["topic"] + " " + q["description"]).lower()} for q in qs]
    qjson = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    body = f"""<div class="crumbs"><a href="/">home</a> / interview</div>
<h1>Embedded, hardware &amp; AI interview questions</h1>
<p class="intro">{len(qs)} questions with real answers: what actually happens in the hardware, the code, and the follow-ups
interviewers ask next. Search, or pick a topic.</p>
<input class="search" id="qsearch" type="search" placeholder="search: ltssm, hbm4, nvlink, dma, cuda..." aria-label="Search interview questions" autocomplete="off" />
<ul class="results" id="qresults" aria-live="polite"></ul>
<p class="tgroup">$ ls ./embedded/</p>
<div class="tgrid">{emb}</div>
<p class="tgroup">$ ls ./hardware-and-ai/</p>
<div class="tgrid">{tech}</div>
<script type="application/json" id="qdata">{qjson}</script>
{SEARCH_JS}
{SIGNUP}"""
    ld = [crumbs_ld([("Home", "/"), ("Interview questions", "/interview/")]),
          {"@context": "https://schema.org", "@type": "ItemList",
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/interview/{topic_id(t)}/",
                                "name": f"{t} interview questions"} for i, t in enumerate(TOPICS)]}]
    desc = ("Interview questions with detailed answers: PCIe, DMA, Linux drivers, embedded C, GPUs and CUDA, AI chips, "
            "HBM, semiconductors, NVLink, CXL and data center hardware.")
    return page("Embedded, Hardware & AI Interview Questions (with Answers) | HackWithAI", desc, "/interview/", body, ld)


def topic_page(t, qs):
    items = [q for q in qs if q["topic"] == t]
    tid = topic_id(t)
    path = f"/interview/{tid}/"
    sections = []
    for lvl in LEVELS:
        lv = [q for q in items if q["level"] == lvl]
        if lv:
            lis = "".join(f'<li><a href="/interview/{q["slug"]}/"><span class="q">{esc(q["title"])}</span></a></li>' for q in lv)
            sections.append(f'<h2 class="lvlh">{lvl.lower()}</h2><ul class="qlist compact">{lis}</ul>')
    others = "".join(f'<a href="/interview/{topic_id(o)}/">{esc(o)}</a>' for o in TOPICS
                     if o != t and any(q["topic"] == o for q in qs))
    body = f"""<div class="crumbs"><a href="/">home</a> / <a href="/interview/">interview</a> / {esc(t.lower())}</div>
<h1>{esc(t)} interview questions</h1>
<p class="intro">{len(items)} questions. {esc(TOPIC_BLURB[t])}</p>
{''.join(sections)}
<section class="related"><h2>$ ls ../other-topics/</h2><div class="chiprow">{others}</div></section>
{SIGNUP}"""
    ld = [crumbs_ld([("Home", "/"), ("Interview questions", "/interview/"), (t, path)]),
          {"@context": "https://schema.org", "@type": "ItemList",
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/interview/{q['slug']}/",
                                "name": q["title"]} for i, q in enumerate(items)]}]
    desc = f"{t} interview questions with detailed answers. {TOPIC_BLURB[t]}"
    suffix = "Embedded Interview Questions" if t in EMBEDDED_TOPICS else "Tech Interview Questions"
    return path, page(f"{t} Interview Questions (with Answers) | {suffix}", desc, path, body, ld)


def homepage_interview_block(qs):
    emb, tech = topic_cards(qs)
    return f"""<!-- INTERVIEW:START (generated by _tools/build.py; edit _content/interview) -->
<section class="section iq" id="interview">
  <div class="section-inner">
    <div class="section-head">
      <h2 class="section-title"><span class="prompt">$ ls</span> ./interview-questions/</h2>
      <span class="section-sub">{len(qs)} questions with real answers · <a href="/interview/">see all</a></span>
    </div>
    <form class="iq-search" action="/interview/" method="get" role="search">
      <input name="q" type="search" placeholder="search: ltssm, hbm4, nvlink, dma, cuda..." aria-label="Search interview questions" />
      <button type="submit">search</button>
    </form>
    <p class="iq-group">// embedded &amp; linux</p>
    <div class="iq-grid">{emb}</div>
    <p class="iq-group">// hardware, gpus &amp; ai</p>
    <div class="iq-grid">{tech}</div>
  </div>
</section>
<!-- INTERVIEW:END -->"""


def hero_stats_block(qs):
    n_topics = len({q["topic"] for q in qs})
    return f"""<!-- HERO-STATS:START (generated by _tools/build.py) -->
  <div class="hero-stats">
    <div>
      <span class="stat-num">{len(qs)}</span>
      <span class="stat-label">Interview questions</span>
    </div>
    <div>
      <span class="stat-num">{n_topics}</span>
      <span class="stat-label">Topics</span>
    </div>
    <div>
      <span class="stat-num">15yrs</span>
      <span class="stat-label">Embedded systems exp.</span>
    </div>
  </div>
  <!-- HERO-STATS:END -->"""


# ---------------------------------------------------------------- free prompt samples

COPY_JS = """<script>
document.querySelectorAll('article pre').forEach(pre => {
  const b = document.createElement('button'); b.className = 'copy'; b.type = 'button'; b.textContent = 'copy';
  b.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(pre.querySelector('code').innerText); b.textContent = 'copied'; }
    catch (e) { b.textContent = 'select + copy'; }
    setTimeout(() => { b.textContent = 'copy'; }, 1500);
  });
  pre.classList.add('has-copy');
  pre.appendChild(b);
});
</script>"""


def parse_pack(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        sys.exit(f"{path.name}: missing front matter")
    meta = dict(line.split(": ", 1) for line in m.group(1).splitlines() if ": " in line)
    for k in ("title", "slug", "tag", "tagname", "total", "samples", "description"):
        if not meta.get(k):
            sys.exit(f"{path.name}: missing '{k}'")
    if meta["slug"] not in PACK_ORDER:
        sys.exit(f"{path.name}: unknown pack slug {meta['slug']!r}")
    prompts, _, contents = m.group(2).partition("<!-- contents -->")
    meta.update(prompts=prompts, contents=contents, n=len(meta["samples"].split(",")))
    return meta


def pack_page(k, all_packs):
    path = f"/prompts/{k['slug']}/"
    md = lambda s: markdown.markdown(s, extensions=["fenced_code", "tables"])
    others = "".join(f'<li><a href="/prompts/{o["slug"]}/">{esc(o["title"])}: free prompts</a></li>'
                     for o in all_packs if o is not k)
    body = f"""<div class="crumbs"><a href="/">home</a> / <a href="/prompts/">prompts</a> / {esc(k['slug'])}</div>
<article>
  <h1>{esc(k['title'])}: {k['n']} free prompts</h1>
  <div class="chips"><span class="chip">{esc(k['tagname'])}</span><span class="chip level">{k['n']} of {k['total']} prompts, free</span></div>
  <div class="card howto"><span class="label">// how to use these</span><ol>
    <li>Open a new chat in ChatGPT, Claude, Gemini or any capable model.</li>
    <li>Paste the first block below to set the context, then the prompt that matches your problem.</li>
    <li>Replace every <code>[bracket]</code> with real evidence: logs, register dumps, code, numbers.</li>
    <li>Run the next step it suggests, paste the result back, repeat.</li></ol></div>
  {md(k['prompts'])}
  <h2>What's in the full pack</h2>
  <p>The full {esc(k['title'])} has {k['total']} prompts. It isn't released yet; subscribe below to hear when it is.</p>
  <div class="toc">{md(k['contents'])}</div>
</article>
<section class="related"><h2>$ ls ../other-packs/</h2><ul>{others}</ul></section>
{SIGNUP}
{COPY_JS}"""
    ld = [crumbs_ld([("Home", "/"), ("Free prompts", "/prompts/"), (k["title"], path)]),
          {"@context": "https://schema.org", "@type": "Article", "headline": f"{k['title']}: free prompts"[:110],
           "description": k["description"], "dateModified": TODAY, "mainEntityOfPage": SITE + path,
           "author": {"@type": "Person", "name": "HackWithAI"}}]
    return path, page(f"{k['title']}: Free AI Prompts | HackWithAI", k["description"], path, body, ld)


def packs_index(packs):
    lis = "".join(
        f'<li><a href="/prompts/{k["slug"]}/"><span class="q">{esc(k["title"])}'
        f'<span class="lvl">{k["n"]} free · {k["total"]} in full pack</span></span>'
        f'<span class="a">{esc(k["description"])}</span></a></li>' for k in packs)
    body = f"""<div class="crumbs"><a href="/">home</a> / prompts</div>
<h1>Free AI prompts for engineers</h1>
<p class="intro">Copy-paste prompts for ChatGPT, Claude and Gemini, written by an embedded engineer: they make the model
reason from your logs, registers and code instead of giving generic advice. {sum(k['n'] for k in packs)} free prompts from
{len(packs)} packs.</p>
<section class="topic"><ul class="qlist">{lis}</ul></section>
{SIGNUP}"""
    ld = [crumbs_ld([("Home", "/"), ("Free prompts", "/prompts/")]),
          {"@context": "https://schema.org", "@type": "ItemList",
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/prompts/{k['slug']}/",
                                "name": k["title"]} for i, k in enumerate(packs)]}]
    desc = ("Free AI prompts for embedded and Linux engineers: PCIe and DMA debugging, GPIO and interrupts, kernel "
            "debugging, C code review, technical writing and more. Works with ChatGPT, Claude and Gemini.")
    return page("Free AI Prompts for Embedded & Linux Engineers | HackWithAI", desc, "/prompts/", body, ld)


def build_prompts():
    packs = sorted((parse_pack(p) for p in PR_SRC.glob("*.md")), key=lambda k: PACK_ORDER.index(k["slug"]))
    if PR_OUT.exists():
        shutil.rmtree(PR_OUT)
    paths = []
    for k in packs:
        path, doc = pack_page(k, packs)
        d = ROOT / path.strip("/")
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(doc, encoding="utf-8")
        paths.append(path)
    (PR_OUT / "index.html").write_text(packs_index(packs), encoding="utf-8")
    print(f"prompts: {len(packs)} packs, {sum(k['n'] for k in packs)} free prompts")
    return ["/prompts/"] + paths


# ---------------------------------------------------------------- weekly challenges

C_WORDS = set("""auto break case char const continue default do double else enum extern float for goto if inline int
long register return short signed sizeof static struct switch typedef union unsigned void volatile while bool
size_t ssize_t uint8_t uint16_t uint32_t uint64_t int8_t int16_t int32_t int64_t u8 u16 u32 u64 s8 s16 s32 s64
dma_addr_t irqreturn_t""".split())
C_TOKEN = re.compile(r'(?P<c>//[^\n]*|/\*.*?\*/)|(?P<s>"(?:\\.|[^"\\\n])*")|(?P<id>[A-Za-z_]\w*)', re.S)


def highlight_c(code):
    out, pos = [], 0
    for m in C_TOKEN.finditer(code):
        out.append(esc(code[pos:m.start()]))
        t = m.group(0)
        if m.group("c"):
            out.append(f'<span class="comment">{esc(t)}</span>')
        elif m.group("s"):
            out.append(f'<span class="str">{esc(t)}</span>')
        elif t in C_WORDS:
            out.append(f'<span class="keyword">{t}</span>')
        elif code[m.end():m.end() + 40].lstrip(" ").startswith("("):
            out.append(f'<span class="fn">{t}</span>')
        else:
            out.append(esc(t))
        pos = m.end()
    out.append(esc(code[pos:]))
    return "".join(out)


def parse_challenge(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        sys.exit(f"{path.name}: missing front matter")
    c = {}
    for line in m.group(1).splitlines():
        k, _, v = line.partition(":")
        if k.strip():
            c[k.strip()] = v.strip()
    for k in ("week", "title", "topic", "description", "A", "B", "C", "D", "correct", "verdict"):
        if not c.get(k):
            sys.exit(f"{path.name}: missing '{k}'")
    if c["correct"] not in "ABCD" or len(c["correct"]) != 1:
        sys.exit(f"{path.name}: correct must be A, B, C or D")
    c["week"] = int(c["week"])
    body = m.group(2)
    code = re.search(r"```c\n(.*?)\n```", body, re.S)
    if not code or "<!-- answer -->" not in body:
        sys.exit(f"{path.name}: needs a ```c block and an <!-- answer --> line")
    c["code"] = code.group(1)
    c["writeup"] = body.split("<!-- answer -->", 1)[1]
    return c


def js_str(s):
    return json.dumps(s, ensure_ascii=False).replace("</", "<\\/")


def homepage_block(c):
    opts = "\n".join(f'      <button class="predict-opt" data-opt="{k}">{k}. {esc(c[k])}</button>' for k in "ABCD")
    right = f'{c["correct"]}. {c[c["correct"]]}'
    return f"""<!-- CHALLENGE:START (generated by _tools/build.py from _content/challenges; edit there) -->
    <span class="predict-label">// weekly challenge #{c['week']} · {esc(c['topic'].lower())}</span>
    <h2 class="predict-title">Predict the <span class="hi">Bug</span></h2>
    <p class="predict-desc">One real embedded or kernel bug every week. Read the code, pick an answer, check it. Subscribers get the full write-up with the fix the following week.</p>

<pre class="code-block"><span class="comment">// Week #{c['week']}: {esc(c['title'])}</span>

{highlight_c(c['code'])}</pre>

    <div class="predict-options">
{opts}
    </div>

    <div class="predict-result" id="predict-result" role="status" aria-live="polite"></div>

    <div class="predict-leaderboard">
      // new puzzle every week · <a href="#waitlist">get the write-up in your inbox →</a> · <a href="/challenges/">past challenges →</a>
    </div>
    <script>
    (function () {{
      var CORRECT = {js_str(c['correct'])}, RIGHT = {js_str(right)}, WHY = {js_str(c['verdict'])};
      var opts = document.querySelectorAll('.predict-opt'), result = document.getElementById('predict-result');
      opts.forEach(function (b) {{
        b.addEventListener('click', function () {{
          var ok = b.dataset.opt === CORRECT;
          opts.forEach(function (o) {{ o.disabled = true; if (o.dataset.opt === CORRECT) o.classList.add('correct'); }});
          if (!ok) b.classList.add('wrong');
          result.textContent = (ok ? '✓ Correct. ' : '✗ Not quite. The answer is ' + RIGHT + '. ') + WHY;
          result.style.borderColor = ok ? 'var(--green)' : 'var(--red)';
          result.classList.add('show');
          if (window.goatcounter && window.goatcounter.count)
            window.goatcounter.count({{ path: 'challenge-{c['week']}-' + (ok ? 'right' : 'wrong'), event: true }});
        }});
      }});
    }})();
    </script>
    <!-- CHALLENGE:END -->"""


def challenge_page(c):
    path = f"/challenges/week-{c['week']}/"
    opts = "".join(f"<li>{k}. {esc(c[k])}</li>" for k in "ABCD")
    date = f'<span class="chip">{esc(c["date"])}</span>' if c.get("date") else ""
    body = f"""<div class="crumbs"><a href="/">home</a> / <a href="/challenges/">challenges</a> / week {c['week']}</div>
<article>
  <h1>Predict the Bug #{c['week']}: {esc(c['title'])}</h1>
  <div class="chips"><span class="chip">{esc(c['topic'])}</span>{date}</div>
  <p>What's wrong with this code? Pick an answer before you open the solution.</p>
  <pre><code>{highlight_c(c['code'])}</code></pre>
  <ul class="opts">{opts}</ul>
  <details class="reveal"><summary>Show the answer</summary>
    <p class="correct">{c['correct']}. {esc(c[c['correct']])}</p>
    {markdown.markdown(c['writeup'], extensions=["fenced_code", "tables"])}
  </details>
</article>
<section class="related"><h2>$ ls ../more/</h2><ul>
  <li><a href="/#predict">This week's challenge</a></li>
  <li><a href="/challenges/">All past challenges</a></li>
  <li><a href="/interview/">Embedded, hardware &amp; AI interview questions</a></li>
</ul></section>
{SIGNUP}"""
    ld = [crumbs_ld([("Home", "/"), ("Challenges", "/challenges/"), (f"Week {c['week']}", path)])]
    title = f"Predict the Bug #{c['week']}: {c['title']} | HackWithAI"
    return path, page(title, c["description"], path, body, ld)


def challenges_index(cs):
    current = cs[-1]
    items = [f'<li><a href="/#predict"><span class="q">Week #{current["week"]}: {esc(current["title"])}'
             f'<span class="lvl">this week</span></span><span class="a">{esc(current["topic"])}</span></a></li>']
    items += [f'<li><a href="/challenges/week-{c["week"]}/"><span class="q">Week #{c["week"]}: {esc(c["title"])}</span>'
              f'<span class="a">{esc(c["topic"])} · answer and write-up</span></a></li>' for c in reversed(cs[:-1])]
    body = f"""<div class="crumbs"><a href="/">home</a> / challenges</div>
<h1>Predict the Bug: past challenges</h1>
<p class="intro">A real embedded or Linux kernel bug every week. Each one has the code, four options and a full write-up of the fix.</p>
<section class="topic"><ul class="qlist">{''.join(items)}</ul></section>
{SIGNUP}"""
    ld = [crumbs_ld([("Home", "/"), ("Challenges", "/challenges/")])]
    desc = "Weekly embedded systems and Linux kernel bug challenges with answers: DMA, interrupts, locking, C pitfalls and more."
    return page("Predict the Bug: Weekly Embedded & Kernel Challenges | HackWithAI", desc, "/challenges/", body, ld)


def welcome_block(c):
    return f"""<!-- LAST-ANSWER:START (generated by _tools/build.py) -->
  <h2><span class="prompt">$ cat</span> week-{c['week']}-answer.md</h2>
  <p>Last week's challenge: <strong>{esc(c['title'])}</strong></p>
  <p><strong>{c['correct']}. {esc(c[c['correct']])}</strong></p>
  <p>{esc(c['verdict'])}</p>
  <div class="actions"><a class="btn" href="/challenges/week-{c['week']}/">Full write-up and fix →</a><a class="btn" href="/#predict">Try this week's bug →</a></div>
  <!-- LAST-ANSWER:END -->"""


def replace_marked(path, name, block):
    text = path.read_text(encoding="utf-8")
    pat = re.compile(r"<!-- " + name + r":START.*?<!-- " + name + r":END -->", re.S)
    if len(pat.findall(text)) != 1:
        sys.exit(f"{path.name}: expected exactly one {name} marker pair")
    path.write_text(pat.sub(lambda _: block, text), encoding="utf-8")


def build_challenges():
    cs = sorted((parse_challenge(p) for p in CH_SRC.glob("week-*.md")), key=lambda c: c["week"])
    if not cs:
        return []
    if len({c["week"] for c in cs}) != len(cs):
        sys.exit("duplicate challenge week")
    if CH_OUT.exists():
        shutil.rmtree(CH_OUT)
    paths = []
    for c in cs[:-1]:
        path, doc = challenge_page(c)
        d = ROOT / path.strip("/")
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(doc, encoding="utf-8")
        paths.append(path)
    CH_OUT.mkdir(exist_ok=True)
    (CH_OUT / "index.html").write_text(challenges_index(cs), encoding="utf-8")
    replace_marked(ROOT / "index.html", "CHALLENGE", homepage_block(cs[-1]))
    if len(cs) > 1:
        replace_marked(ROOT / "welcome.html", "LAST-ANSWER", welcome_block(cs[-2]))
    print(f"challenges: week #{cs[-1]['week']} on homepage, {len(cs) - 1} archived")
    return ["/challenges/"] + paths


def write_sitemap(paths):
    urls = [("/", "weekly"), ("/interview/", "weekly")] + [(p, "weekly" if p == "/challenges/" else "monthly")
                                                            for p in paths]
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
    for t in TOPICS:
        if not any(q["topic"] == t for q in qs):
            continue
        if topic_id(t) in slugs:
            sys.exit(f"topic id {topic_id(t)!r} collides with a question slug")
        path, doc = topic_page(t, qs)
        d = ROOT / path.strip("/")
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(doc, encoding="utf-8")
        paths.append(path)
    replace_marked(ROOT / "index.html", "INTERVIEW", homepage_interview_block(qs))
    replace_marked(ROOT / "index.html", "HERO-STATS", hero_stats_block(qs))
    print(f"interview: {len(qs)} questions, {len(paths) - len(qs)} topic pages")
    write_sitemap(build_challenges() + build_prompts() + paths)
    print("sitemap.xml updated")


if __name__ == "__main__":
    main()
