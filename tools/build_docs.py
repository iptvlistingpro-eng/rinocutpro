#!/usr/bin/env python3
"""Regenerates README.md, GUIDE.md, CHANGELOG.md and docs/index.html from
docs/releases.json (the list of versions) and tools/content.json (features & recipes).

To publish a new version: add an entry at the TOP of docs/releases.json, upload the .dmg
to a GitHub Release with the same tag, then run:  python3 tools/build_docs.py
"""
import json, html, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
rel = json.loads((ROOT / "docs/releases.json").read_text())
C = json.loads((ROOT / "tools/content.json").read_text())
repo = rel["repo"]; R = rel["releases"]; L = R[0]
def url(r): return f"https://github.com/{repo}/releases/download/{r['tag']}/{r['file']}"
PAGE = f"https://{repo.split('/')[0]}.github.io/{repo.split('/')[1]}/"
e = html.escape
groups = []
for f in C["features"]:
    if f["group"] not in groups: groups.append(f["group"])

REQ = [
    "macOS 14 (Sonoma) or newer",
    "A Mac with Apple Silicon (M1 or newer). Intel Macs are not supported",
    "About 50 MB of free disk space for the app; optional AI add-ons download more (see below)",
]
LANGS = "English, Tiếng Việt, 简体中文, Español, Português (Brasil), हिन्दी, Bahasa Indonesia, 日本語, 한국어, ไทย"
INSTALL = [
    f"Download **{L['file']}** from the [latest release](https://github.com/{repo}/releases/latest).",
    "Open the DMG and drag **RinoCut Pro** into the **Applications** folder.",
    "Open RinoCut Pro from Applications (see the note below for the first launch).",
    "Pick your language in the toolbar (globe icon) if you want something other than your system language.",
]
GATE = [
    "Builds marked *not notarized* are signed with a Developer ID certificate but have not been scanned by Apple, so macOS may say the app “cannot be opened”. This is expected. To open it once:",
    "**Right-click** (or Control-click) RinoCut Pro in Applications → **Open** → **Open**. *or*",
    "Open **System Settings → Privacy & Security**, scroll down and click **Open Anyway** next to RinoCut Pro. *or*",
    "In Terminal run: `xattr -dr com.apple.quarantine \"/Applications/RinoCut Pro.app\"`",
    "You only need to do this once per downloaded version.",
]
VERIFY = f"To verify the download, compare its checksum with the one in the table: `shasum -a 256 {L['file']}`"
ADDONS = [
    "**Offline Whisper subtitles** and **Demucs vocal separation** are optional add-ons installed from inside the app (Python 3 required). They download several hundred MB once and run entirely on your Mac.",
    "**Apple speech recognition** and **Personal Voice** use macOS features; macOS will ask for permission the first time. On macOS 26 or newer speech recognition runs on your Mac; on older versions some languages (for example Vietnamese) are processed by Apple.",
    "**Premium voices** (ElevenLabs, OpenAI, Google, Azure, FPT.AI) need your own API key, entered in the app. Keys stay on your Mac.",
    "Reading view counts from a video link (A/B tests) only works for pages the platform shows publicly; otherwise type the numbers in manually.",
]
FAQ = [
    ("Does it upload my videos?", "Editing and rendering happen on your Mac, and so do the optional Whisper and Demucs add-ons. Some features use the network when you choose them: cloud voices send the text to read to the provider whose API key you entered, on macOS versions before 26 Vietnamese speech recognition sends the speech audio to Apple, reading view counts fetches the page you paste, the app asks GitHub once a day whether a new version is available, and the add-ons download files once when installed."),
    ("macOS says the app is damaged or cannot be opened", "See “First launch” above. Builds that are not notarized need a one-time manual approval."),
    ("Will it run on an Intel Mac?", "No. RinoCut Pro is built for Apple Silicon only."),
    ("Where are my projects stored?", "Projects are `.rinocut` files in the folder you choose. App data (templates, music library, post log, backups index) lives in `~/Library/Application Support/RinoCut`."),
    ("How do I back everything up?", "Home → More → Backup creates a `.rinocutbackup` file with your templates, music library, A/B tests, B-roll library, post planner and settings. Use “Verify” to check it before you rely on it."),
]

def md_features():
    o = []
    for g in groups:
        o.append(f"\n### {g}\n")
        for f in C["features"]:
            if f["group"] == g: o.append(f"- **{f['name']}** — {f['what']}  \n  *Where:* {f['where']}")
    return "\n".join(o)

def md_versions():
    o = ["| Version | Date | Download | macOS | Chip | Notarized | SHA-256 |", "|---|---|---|---|---|---|---|"]
    for r in R:
        o.append(f"| {r['version']} | {r['date']} | [{r['file']}]({url(r)}) ({r['size_mb']} MB) | {r['min_macos']}+ | {r['arch']} | {'Yes' if r['notarized'] else 'No'} | `{r['sha256'][:16]}…` |")
    return "\n".join(o)

def md_install():
    o = [f"{i+1}. {s}" for i, s in enumerate(INSTALL)]
    o += ["", "#### First launch (builds that are not notarized)", ""] + [f"- {s}" if not s.startswith("Builds") and not s.startswith("You only") else s for s in GATE] + ["", VERIFY]
    return "\n".join(o)

def md_recipes():
    o = []
    for r in C["recipes"]:
        o.append(f"\n### {r['emoji']} {r['title']}  \n*{r['time']}*\n")
        for i, s in enumerate(r["steps"]): o.append(f"{i+1}. {s['text']}  \n   *Where:* {s['where']}")
    return "\n".join(o)

readme = f"""<p align="center"><img src="docs/assets/logo.png" width="96" alt="RinoCut Pro"></p>

# RinoCut Pro for macOS

A native video editor for creators: smart editing, viral-ready shorts, voiceover, karaoke, multi-platform posting tools and 4K export. Everything runs on your Mac.

**Latest version: {L['version']}** · [Download {L['file']}]({url(L)}) · [Website & guide]({PAGE}) · [User guide](GUIDE.md) · [Changelog](CHANGELOG.md)

## Requirements
{chr(10).join('- '+x for x in REQ)}

## Install
{md_install()}

## All versions
{md_versions()}

## What it does
{md_features()}

## Languages
{LANGS}

## Notes
{chr(10).join('- '+x for x in ADDONS)}

---
This repository hosts the installers, release notes and documentation. The app’s source code is not published here.
"""
guide = f"""# RinoCut Pro — User guide

Latest version: **{L['version']}** · [Download]({url(L)}) · [All versions]({PAGE})

## 1. Requirements
{chr(10).join('- '+x for x in REQ)}

## 2. Install
{md_install()}

## 3. Optional add-ons and permissions
{chr(10).join('- '+x for x in ADDONS)}

## 4. Quick recipes
Step-by-step recipes taken from the in-app guide (Home → More → Guide).
{md_recipes()}

## 5. Feature reference
{md_features()}

## 6. FAQ
{chr(10).join(f'**{q}**  {chr(10)}{a}{chr(10)}' for q,a in FAQ)}
"""
cl = ["# Changelog\n"]
for r in R:
    cl.append(f"## {r['version']} — {r['date']}\n\n{r['notes']}\n\n- Download: [{r['file']}]({url(r)})\n- SHA-256: `{r['sha256']}`\n- Requires macOS {r['min_macos']}+ · {r['arch']} · Notarized: {'yes' if r['notarized'] else 'no'}\n")
    hl = r.get("highlights")
    if hl == "whatsNew": hl = C["whatsNew"]
    if hl: cl.append("**Highlights**\n\n" + "\n".join("- " + x for x in hl) + "\n")
(ROOT / "README.md").write_text(readme); (ROOT / "GUIDE.md").write_text(guide); (ROOT / "CHANGELOG.md").write_text("\n".join(cl))

# ---------- website ----------
def inline(t):
    t = e(t)
    import re
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t); t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
    t = re.sub(r"\*(.+?)\*", r"<i>\1</i>", t); return t
vers = "".join(f"<tr><td><b>{e(r['version'])}</b></td><td>{e(r['date'])}</td><td>{e(r['arch'])}</td><td>macOS {e(r['min_macos'])}+</td><td>{'Yes' if r['notarized'] else 'No'}</td><td>{r['size_mb']} MB</td><td><a class='btn sm' href='{url(r)}'>Download</a></td><td class='mono'>{r['sha256'][:12]}…</td></tr>" for r in R)
def _hl(r):
    h = r.get("highlights")
    if not h or h == "whatsNew": return ""
    return "<ul>" + "".join(f"<li>{e(x)}</li>" for x in h) + "</ul>"
notes = "".join(f"<li><b>{e(r['version'])}</b> — {inline(r['notes'])}{_hl(r)}</li>" for r in R)
feat = ""
for g in groups:
    feat += f"<h3>{e(g)}</h3><div class='grid'>" + "".join(f"<div class='card'><h4>{e(f['name'])}</h4><p>{e(f['what'])}</p><small>{e(f['where'])}</small></div>" for f in C['features'] if f['group']==g) + "</div>"
rec = "".join(f"<details><summary>{r['emoji']} {e(r['title'])} <span class='time'>{e(r['time'])}</span></summary><ol>" + "".join(f"<li>{e(s['text'])}<small>{e(s['where'])}</small></li>" for s in r['steps']) + "</ol></details>" for r in C["recipes"])
faq = "".join(f"<details><summary>{e(q)}</summary><p>{inline(a)}</p></details>" for q,a in FAQ)
page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>RinoCut Pro — video editor for macOS</title><meta name="description" content="RinoCut Pro: native macOS video editor with smart editing, shorts, voiceover, karaoke and 4K export.">
<link rel="icon" href="assets/favicon.png"><style>
:root{{--bg:#0d0b16;--panel:#16132a;--line:#2a2548;--mute:#9a95b8;--fg:#f2f0ff;--a:#8b5cf6;--b:#3b82f6}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--fg);font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}}
body:before{{content:"";position:fixed;inset:0 0 auto 0;height:420px;background:radial-gradient(600px 300px at 15% 0,#8b5cf633,transparent),radial-gradient(500px 260px at 85% 0,#00c2ff1f,transparent);pointer-events:none}}
.wrap{{max-width:1040px;margin:0 auto;padding:0 24px;position:relative}}nav{{display:flex;gap:22px;align-items:center;padding:20px 0}}nav img{{width:34px;height:34px}}nav b{{font-size:18px;margin-right:auto}}nav a{{color:var(--mute);text-decoration:none;font-size:14px}}nav a:hover{{color:var(--fg)}}
.hero{{text-align:center;padding:56px 0 40px}}.hero img{{width:112px;filter:drop-shadow(0 10px 30px #8b5cf688)}}h1{{font-size:46px;line-height:1.15;margin:18px 0 10px;letter-spacing:-.02em}}h1 span{{background:linear-gradient(90deg,var(--a),var(--b));-webkit-background-clip:text;color:transparent}}
.lead{{color:var(--mute);max-width:640px;margin:0 auto 26px;font-size:18px}}.btn{{display:inline-block;background:linear-gradient(135deg,var(--a),var(--b));color:#fff;text-decoration:none;padding:13px 26px;border-radius:12px;font-weight:600;box-shadow:0 8px 24px #8b5cf655}}.btn.sm{{padding:6px 14px;font-size:13px;border-radius:9px;box-shadow:none}}
.meta{{color:var(--mute);font-size:13px;margin-top:12px}}section{{padding:34px 0}}h2{{font-size:28px;margin:0 0 6px;letter-spacing:-.01em}}h2:after{{content:"";display:block;width:44px;height:4px;border-radius:4px;background:linear-gradient(90deg,var(--a),var(--b));margin-top:8px}}h3{{margin:26px 0 10px;color:#cfc8ff}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:14px}}.card{{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:16px}}.card h4{{margin:0 0 6px;font-size:16px}}.card p{{margin:0 0 8px;color:#cfcbe6;font-size:14px}}small{{display:block;color:var(--mute);font-size:12px}}
table{{width:100%;border-collapse:collapse;background:var(--panel);border:1px solid var(--line);border-radius:14px;overflow:hidden;font-size:14px}}th,td{{padding:10px 12px;text-align:left;border-bottom:1px solid var(--line)}}th{{color:var(--mute);font-weight:600;font-size:12px;text-transform:uppercase}}tr:last-child td{{border:0}}.mono,code{{font-family:ui-monospace,Menlo,monospace;font-size:12.5px}}code{{background:#241f45;padding:2px 6px;border-radius:6px}}
details{{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:12px 16px;margin:10px 0}}summary{{cursor:pointer;font-weight:600}}.time{{color:var(--mute);font-weight:400;font-size:13px;margin-left:8px}}ol{{margin:10px 0 0;padding-left:22px}}li{{margin:6px 0}}
.steps{{counter-reset:s;list-style:none;padding:0}}.steps li{{counter-increment:s;background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:12px 16px 12px 56px;position:relative}}.steps li:before{{content:counter(s);position:absolute;left:14px;top:12px;width:28px;height:28px;border-radius:50%;background:linear-gradient(135deg,var(--a),var(--b));text-align:center;line-height:28px;font-weight:700}}
.note{{border-left:4px solid #f59e0b;background:#2a2112;padding:12px 16px;border-radius:10px;margin:14px 0;color:#f5deb3}}footer{{color:var(--mute);font-size:13px;padding:30px 0 50px;text-align:center}}a{{color:#a5b4fc}}@media(max-width:640px){{h1{{font-size:32px}}table{{display:block;overflow-x:auto}}}}
</style></head><body><div class="wrap">
<nav><img src="assets/logo.png" alt=""><b>RinoCut Pro</b><a href="#download">Download</a><a href="#install">Install</a><a href="#features">Features</a><a href="#guide">Guide</a><a href="#faq">FAQ</a><a href="https://github.com/{repo}">GitHub</a></nav>
<div class="hero"><img src="assets/logo.png" alt="RinoCut Pro logo"><h1>Edit faster. <span>Post smarter.</span></h1>
<p class="lead">A native macOS video editor for creators: smart editing, viral-ready shorts, voiceover, karaoke and 4K export. Everything runs on your Mac.</p>
<a class="btn" href="{url(L)}">Download RinoCut Pro {e(L['version'])}</a>
<div class="meta">macOS {e(L['min_macos'])}+ · {e(L['arch'])} · {L['size_mb']} MB · Notarized: {'yes' if L['notarized'] else 'not yet'}</div></div>
<section id="download"><h2>Versions</h2><p style="color:var(--mute)">Every release, with its checksum. Older versions stay available.</p>
<table><tr><th>Version</th><th>Date</th><th>Chip</th><th>System</th><th>Notarized</th><th>Size</th><th></th><th>SHA-256</th></tr>{vers}</table><ul>{notes}</ul></section>
<section id="install"><h2>Install</h2><ol class="steps">{"".join(f"<li>{inline(s)}</li>" for s in INSTALL)}</ol>
<div class="note"><b>First launch.</b> {inline(GATE[0])}<ul>{"".join(f"<li>{inline(s)}</li>" for s in GATE[1:4])}</ul>{inline(GATE[4])}</div><p>{inline(VERIFY)}</p>
<h3>Requirements</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in REQ)}</ul><h3>Optional add-ons &amp; permissions</h3><ul>{"".join(f"<li>{inline(x)}</li>" for x in ADDONS)}</ul><p style="color:var(--mute)">Languages: {e(LANGS)}</p></section>
<section id="features"><h2>Features</h2>{feat}</section>
<section id="guide"><h2>Quick recipes</h2><p style="color:var(--mute)">Also available in the app: Home → More → Guide.</p>{rec}</section>
<section id="faq"><h2>FAQ</h2>{faq}</section>
<footer>RinoCut Pro · installers, release notes and docs only; source code is not published here. · <a href="https://github.com/{repo}/releases">All releases</a></footer>
</div></body></html>"""
(ROOT / "docs/index.html").write_text(page)
print("generated for", L["version"])
