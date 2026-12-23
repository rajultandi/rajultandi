"""Rebuild assets/header.svg, assets/contributions.svg and the README's PR section from live data.

Run: python scripts/build_svgs.py   (needs the GitHub CLI `gh`: logged in locally, GH_TOKEN in Actions)
The refresh workflow runs it every hour, so the profile never needs a hand update.
Theme: an original straw-hat pirate voyage (night sea, sailing ship, wanted poster).
Mobile-first: one 520px column. Base states are visible, so it still reads where animations don't run.
"""
import base64
import json
import os
import re
import shutil
import subprocess
import urllib.request
from html import escape

LOGIN = "rajultandi"
NAME = "Rajul Tandi"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GH = shutil.which("gh") or r"C:\Program Files\GitHub CLI\gh.exe"
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Consolas,'Liberation Mono',monospace"
SERIF = "Georgia,'Times New Roman',serif"
W = 520
GREEN, AMBER, BLUE, MUTED, GOLD, RED = "#3fb950", "#d29922", "#58a6ff", "#8b949e", "#f4c95d", "#e63946"
SEA, SEA2 = "#0b1a33", "#10233f"
LANG = {"Python": "#3572A5", "JavaScript": "#f1e05a", "TypeScript": "#3178c6", "Go": "#00ADD8",
        "Java": "#b07219", "Rust": "#dea584"}
SEARCH = "https://github.com/search?type=pullrequests&q=is%3Apr+author%3A{0}+is%3A{1}+-user%3A{0}"


def gh(*args):
    return json.loads(subprocess.run([GH, *args], capture_output=True, text=True,
                                     encoding="utf-8", check=True).stdout)


def stars(n):
    return f"{n / 1000:.1f}k".replace(".0k", "k") if n >= 1000 else str(n)


def clean(title):
    # "fix(ui): keep the panel" -> "Keep the panel"
    t = re.sub(r"^\w+(\([^)]*\))?!?:\s*", "", title)
    return t[:1].upper() + t[1:]


def clip(s, n):
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def data():
    items = [p for p in gh("search", "prs", "--author", LOGIN, "--limit", "200", "--json",
                           "repository,number,title,state,url")
             if not p["repository"]["nameWithOwner"].startswith(LOGIN + "/")
             and p["state"] in ("open", "merged")]
    repos = {}
    for p in items:
        repos.setdefault(p["repository"]["nameWithOwner"], []).append(p)
    meta = {r: gh("api", f"repos/{r}") for r in repos}
    order = sorted(repos, key=lambda r: (not any(p["state"] == "merged" for p in repos[r]),
                                         -meta[r]["stargazers_count"]))
    return items, [(r, repos[r], meta[r]) for r in order]


def avatar():
    url = gh("api", f"users/{LOGIN}")["avatar_url"]
    url += ("&" if "?" in url else "?") + "s=200"
    with urllib.request.urlopen(url, timeout=30) as r:
        return f"data:{r.headers.get_content_type()};base64," + base64.b64encode(r.read()).decode()


def straw_hat(x, y, s=1.0, cls="hat"):
    return (f'<g transform="translate({x},{y}) scale({s})"><g class="{cls}">'
            '<ellipse cx="0" cy="0" rx="27" ry="7" fill="#e9c46a" stroke="#b8892f" stroke-width="1.5"/>'
            '<path d="M-14 0 C-15 -22 15 -22 14 0 Z" fill="#f1d27a" stroke="#b8892f" stroke-width="1.5"/>'
            f'<path d="M-14.3 -6 H14.3 L14.1 -1 H-14.1 Z" fill="{RED}"/>'
            '</g></g>')


SHIP = ('<path d="M0 0 H96 L82 20 H12 Z" fill="#7a4a24" stroke="#4a2c14" stroke-width="1.5"/>'
        '<rect x="12" y="5" width="72" height="3" fill="#a8703d"/>'
        '<line x1="48" y1="0" x2="48" y2="-64" stroke="#4a2c14" stroke-width="3"/>'
        '<path d="M50 -58 C78 -48 78 -14 50 -6 Z" fill="#f3ead3"/>'
        '<path d="M46 -52 C24 -42 24 -16 46 -10 Z" fill="#e8dcc0"/>'
        f'<path class="flag" d="M48 -64 l20 4 l-20 5 Z" fill="{RED}"/>'
        + straw_hat(61, -28, 0.36, "")
        + '<circle cx="58" cy="-40" r="2" fill="#3b2a1a"/><circle cx="64" cy="-40" r="2" fill="#3b2a1a"/>')


def wave(i, y, amp, period, color, opacity, dur, height):
    n = (2 * W) // period + 2
    d = f"M0 {y}" + f" q{period / 4} {-amp} {period / 2} 0 t{period / 2} 0" * n + f" V{height} H0 Z"
    css = f".w{i}{{animation:w{i} {dur}s linear infinite}}@keyframes w{i}{{to{{transform:translateX(-{period}px)}}}}"
    return css, f'<path class="w{i}" d="{d}" fill="{color}" fill-opacity="{opacity}"/>'


def header(items, n_repos):
    merged = sum(p["state"] == "merged" for p in items)
    H = 310
    lines = ["Full Stack & AI Engineer",
             "Sailing through open-source bugs",
             "Python · TypeScript · Go · AI agents",
             "Open to AI / Full Stack roles"]
    slot = 3.2
    total = slot * len(lines)
    parts = []
    for i, s in enumerate(lines):
        a, b = i * slot / total, (i + 1) * slot / total
        e = lambda t: f"{t:.4f}"
        # line 0 starts fully shown: the static fallback where SMIL doesn't run
        parts.append(
            f'<clipPath id="c{i}"><rect x="0" y="96" height="34" width="{W if i == 0 else 0}">'
            f'<animate attributeName="width" dur="{total}s" repeatCount="indefinite" '
            f'keyTimes="0;{e(a)};{e(a + 1.1 / total)};{e(b - 0.05 / total)};{e(b)};1" '
            f'values="0;0;{W};{W};0;0"/></rect></clipPath>'
            f'<text x="28" y="120" class="sub" clip-path="url(#c{i})">{escape(s)}</text>')
    chip = lambda x, w, n, label, c: (
        f'<rect x="{x}" y="140" width="{w}" height="34" rx="17" fill="{c}" fill-opacity=".14" stroke="{c}" stroke-opacity=".55"/>'
        f'<text x="{x + w / 2}" y="162" class="chip" text-anchor="middle"><tspan fill="{c}" font-weight="800">{n}</tspan> {label}</text>')
    # kept clear of the name and typing line
    star_xy = [(16, 14), (150, 16), (240, 12), (330, 30), (360, 92), (400, 64), (430, 16), (505, 84),
               (420, 110), (500, 128), (310, 196), (120, 200), (220, 214), (460, 206)]
    starfield = "".join(f'<circle class="tw" style="animation-delay:{i * 0.37:.2f}s" cx="{x}" cy="{y}" r="{1.2 + (i % 3) * 0.4}" fill="#fff"/>'
                        for i, (x, y) in enumerate(star_xy))
    css_back, back = wave(1, 238, 6, 104, "#1d4e89", 0.55, 7, H)
    css_mid, mid = wave(2, 254, 7, 130, "#16406f", 0.85, 5, H)
    css_front, front = wave(3, 268, 5, 80, "#0e2f55", 1, 4, H)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050d1f"/><stop offset=".75" stop-color="#0f2a52"/><stop offset="1" stop-color="#1b3f6e"/></linearGradient>
<linearGradient id="n" x1="0" x2="1"><stop offset="0" stop-color="{GOLD}"/><stop offset=".5" stop-color="#ff9f43"/><stop offset="1" stop-color="{RED}"/>
<animate attributeName="x1" values="0;-1;0" dur="8s" repeatCount="indefinite"/><animate attributeName="x2" values="1;2;1" dur="8s" repeatCount="indefinite"/></linearGradient>
<filter id="glow" x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="8"/></filter>
<clipPath id="card"><rect width="{W}" height="{H}" rx="18"/></clipPath>
</defs>
<style>
text{{font-family:{FONT}}}
.name{{font-size:36px;font-weight:800}}
.hi{{font-size:16px;fill:{GOLD};font-weight:700;letter-spacing:.5px}}
.sub{{font-size:18px;fill:#e6edf3;font-family:{MONO}}}
.chip{{font-size:14px;fill:#dbe4ee}}
.cur{{animation:b 1s steps(1) infinite}}@keyframes b{{50%{{opacity:0}}}}
.tw{{animation:tw 2.4s ease-in-out infinite}}@keyframes tw{{50%{{opacity:.2}}}}
.hat{{transform-box:fill-box;transform-origin:center;animation:hat 3s ease-in-out infinite}}@keyframes hat{{50%{{transform:rotate(-12deg) translateY(-3px)}}}}
.voyage{{animation:voy 30s linear infinite}}@keyframes voy{{from{{transform:translateX(-520px)}}to{{transform:translateX(180px)}}}}
.bob{{transform-box:fill-box;transform-origin:center bottom;animation:bob 3s ease-in-out infinite}}@keyframes bob{{50%{{transform:translateY(3px) rotate(-4deg)}}}}
.flag{{transform-box:fill-box;transform-origin:left;animation:flag .9s ease-in-out infinite}}@keyframes flag{{50%{{transform:scaleX(.75)}}}}
{css_back}{css_mid}{css_front}
@media (prefers-reduced-motion:reduce){{.cur,.tw,.hat,.voyage,.bob,.flag,.w1,.w2,.w3{{animation:none}}}}
</style>
<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="url(#sky)"/>
{starfield}
<circle cx="468" cy="46" r="30" fill="#f6e7b0" opacity=".35" filter="url(#glow)"/>
<circle cx="468" cy="46" r="18" fill="#f6e7b0"/><circle cx="476" cy="40" r="15" fill="#0a1830" opacity=".9"/>
{back}
<g transform="translate(380,248)"><g class="voyage"><g class="bob">{SHIP}</g></g></g>
{mid}{front}
</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="#30363d"/>
<text x="28" y="40" class="hi">Ahoy! I'm</text>
<text x="28" y="80" class="name" fill="url(#n)">{escape(NAME)}</text>
{straw_hat(268, 46, 0.95)}
{"".join(parts)}
<rect x="18" y="102" width="3" height="22" rx="1.5" fill="{GOLD}" class="cur"/>
{chip(28, 136, merged, "merged PRs", GREEN)}
{chip(174, 150, len(items) - merged, "PRs in review", AMBER)}
{chip(334, 158, n_repos, "OSS projects", BLUE)}
</svg>
'''


def pill(x, y, merged):
    color, label, w = (GREEN, "MERGED", 70) if merged else (AMBER, "IN REVIEW", 84)
    cls = "pm" if merged else "pr"
    return (f'<rect class="{cls}" x="{x}" y="{y - 15}" width="{w}" height="21" rx="10.5" '
            f'fill="{color}" fill-opacity=".15" stroke="{color}" stroke-opacity=".6"/>'
            f'<text x="{x + w / 2}" y="{y}" class="pl" fill="{color}" text-anchor="middle">{label}</text>')


def poster(items, n_repos, av):
    merged = sum(p["state"] == "merged" for p in items)
    total = len(items)
    x, y, w, h = 16, 56, W - 32, 236
    ink, faded = "#3b2a1a", "#6b4f2a"
    stat = lambda cx, n, label, c: (f'<text x="{cx}" y="{y + 172}" class="pn" fill="{c}">{n}</text>'
                                    f'<text x="{cx}" y="{y + 190}" class="plb">{label}</text>')
    bw = w - 186
    return f'''<g class="card" style="animation-delay:.1s">
<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#f1e2b8"/>
<rect x="{x + 7}" y="{y + 7}" width="{w - 14}" height="{h - 14}" rx="3" fill="none" stroke="#8a6a3a" stroke-width="2"/>
<text x="{W / 2}" y="{y + 52}" class="wanted" text-anchor="middle">WANTED</text>
<clipPath id="av"><rect x="{x + 24}" y="{y + 70}" width="128" height="128" rx="4"/></clipPath>
<rect x="{x + 21}" y="{y + 67}" width="134" height="134" rx="5" fill="{ink}"/>
<image href="{av}" x="{x + 24}" y="{y + 70}" width="128" height="128" clip-path="url(#av)" preserveAspectRatio="xMidYMid slice"/>
<text x="{x + 170}" y="{y + 96}" class="pname">{escape(NAME.upper())}</text>
<text x="{x + 170}" y="{y + 116}" class="ptag" fill="{faded}">OPEN-SOURCE PIRATE · BOUNTY</text>
{stat(x + 170, merged, "MERGED", "#2f7d32")}
{stat(x + 260, total - merged, "IN REVIEW", "#a86a12")}
{stat(x + 362, n_repos, "PROJECTS", "#1d4e89")}
<rect x="{x + 170}" y="{y + 202}" width="{bw}" height="10" rx="5" fill="#d9c38f"/>
<rect class="bar" x="{x + 170}" y="{y + 202}" width="{bw}" height="10" rx="5" fill="#d9a23a"/>
<rect class="bar" x="{x + 170}" y="{y + 202}" width="{bw * merged / total:.1f}" height="10" rx="5" fill="#2f7d32"/>
<text x="{x + 170}" y="{y + 226}" class="ptag" fill="{faded}">UPDATED HOURLY FROM GITHUB</text>
</g>'''


def contributions(items, repos, av):
    pad, cw = 16, W - 32
    y = 308
    cards = []
    for i, (repo, ps, m) in enumerate(repos):
        ps = sorted(ps, key=lambda p: (p["state"] != "merged", -p["number"]))
        h = 70 + 30 * len(ps)
        any_m = any(p["state"] == "merged" for p in ps)
        lang = m.get("language") or ""
        st = stars(m["stargazers_count"])
        rows = []
        for j, p in enumerate(ps):
            ry = 88 + j * 30
            mg = p["state"] == "merged"
            num = f"#{p['number']}"
            tx = 16 + (70 if mg else 84) + 10
            rows.append(pill(16, ry, mg)
                        + f'<text x="{tx}" y="{ry}" class="num">{num}</text>'
                        + f'<text x="{tx + 8.5 * len(num) + 8:.0f}" y="{ry}" class="t">'
                        f'{escape(clip(clean(p["title"]), 42 if mg else 40))}</text>')
        lx = 16 + 8 * len(st) + 30
        meta = (f'<text x="16" y="56" class="meta">★ {st}</text>'
                + (f'<circle cx="{lx}" cy="51" r="5" fill="{LANG.get(lang, MUTED)}"/>'
                   f'<text x="{lx + 10}" y="56" class="meta">{escape(lang)}</text>' if lang else "")
                + f'<text x="{cw - 16}" y="56" class="meta" text-anchor="end">{len(ps)} PR{"s" if len(ps) > 1 else ""}</text>')
        cards.append(
            f'<g transform="translate({pad},{y})"><g class="card" style="animation-delay:{0.6 + i * 0.1:.2f}s">'
            f'<rect width="{cw}" height="{h}" rx="14" fill="{SEA2}" stroke="{GREEN if any_m else "#1f3b63"}" stroke-opacity="{0.7 if any_m else 1}"/>'
            f'<rect x="0" y="14" width="4" height="{h - 28}" rx="2" fill="{GREEN if any_m else AMBER}"/>'
            f'<text x="16" y="32" class="repo">{escape(repo)}</text>{meta}'
            + "".join(rows) + "</g></g>")
        y += h + 12
    H = y + 6
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<style>
text{{font-family:{FONT}}}
.h{{font-size:22px;font-weight:800;fill:{GOLD}}}
.wanted{{font-family:{SERIF};font-size:46px;font-weight:900;letter-spacing:8px;fill:#3b2a1a}}
.pname{{font-family:{SERIF};font-size:24px;font-weight:800;fill:#3b2a1a}}
.ptag{{font-size:11px;font-weight:800;letter-spacing:1.2px}}
.pn{{font-family:{SERIF};font-size:32px;font-weight:900}}
.plb{{font-size:11px;font-weight:800;letter-spacing:.8px;fill:#6b4f2a}}
.repo{{font-size:17px;font-weight:700;fill:{BLUE}}}
.meta{{font-size:13px;fill:{MUTED}}}
.num{{font-size:14px;font-family:{MONO};fill:{MUTED}}}
.t{{font-size:14px;fill:#c9d1d9}}
.pl{{font-size:11px;font-weight:800;letter-spacing:.6px}}
.card{{animation:rise .6s ease-out both}}
@keyframes rise{{from{{opacity:0;transform:translateY(16px)}}}}
.bar{{transform-box:fill-box;transform-origin:left;animation:grow 1.4s cubic-bezier(.2,.8,.2,1) .4s both}}
@keyframes grow{{from{{transform:scaleX(0)}}}}
.pm{{animation:glow 2.6s ease-in-out infinite}}
@keyframes glow{{50%{{fill-opacity:.35}}}}
.pr{{animation:pulse 2.6s ease-in-out infinite}}
@keyframes pulse{{50%{{stroke-opacity:.15}}}}
@media (prefers-reduced-motion:reduce){{.card,.bar,.pm,.pr{{animation:none}}}}
</style>
<rect width="{W}" height="{H}" rx="18" fill="{SEA}"/>
<text x="16" y="38" class="h">Open-source bounty board</text>
{poster(items, len(repos), av)}
{"".join(cards)}
</svg>
'''


def readme_section(items, repos):
    merged = sum(p["state"] == "merged" for p in items)
    out = [f"✅ **[{merged} merged]({SEARCH.format(LOGIN, 'merged')})** · "
           f"🟡 **[{len(items) - merged} in review]({SEARCH.format(LOGIN, 'open')})** across {len(repos)} projects. "
           "Every merged PR comes with a regression test. This section refreshes itself every hour.",
           "", "<details>", "<summary><b>Every pull request</b></summary>", "",
           "| Project | PR | What it fixes |", "|---|---|---|"]
    for repo, ps, _ in repos:
        for p in sorted(ps, key=lambda p: (p["state"] != "merged", -p["number"])):
            t = clean(p["title"]).replace("|", "\\|").replace("<", "&lt;")
            mark = "✅" if p["state"] == "merged" else "🟡"
            out.append(f"| [{repo}](https://github.com/{repo}) | {mark} [#{p['number']}]({p['url']}) | {t} |")
    return "\n".join(out + ["", "</details>"])


def update_readme(section):
    path = os.path.join(ROOT, "README.md")
    with open(path, encoding="utf-8") as f:
        s = f.read()
    pat = re.compile(r"(<!-- prs:start -->).*?(<!-- prs:end -->)", re.S)
    assert pat.search(s), "README is missing the <!-- prs:start --> / <!-- prs:end --> markers"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(pat.sub(lambda m: m.group(1) + "\n" + section + "\n" + m.group(2), s))


if __name__ == "__main__":
    assert clean("fix(ui): keep it") == "Keep it" and clean("fix!: Correct x") == "Correct x"
    items, repos = data()
    assert items, "no PRs found"
    av = avatar()
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    for name, svg in (("header.svg", header(items, len(repos))),
                      ("contributions.svg", contributions(items, repos, av))):
        with open(os.path.join(ROOT, "assets", name), "w", encoding="utf-8", newline="\n") as f:
            f.write(svg)
    update_readme(readme_section(items, repos))
    print(f"{len(items)} PRs in {len(repos)} repos")
