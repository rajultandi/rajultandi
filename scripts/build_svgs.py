"""Rebuild assets/header.svg and assets/contributions.svg from live PR data.

Run: python scripts/build_svgs.py   (needs the GitHub CLI `gh`, logged in)
Mobile-first: one 520px column, so text stays readable when the GitHub app shrinks it.
Base states are visible, so the cards still show where animations don't run.
"""
import json
import os
import re
import shutil
import subprocess
from html import escape

LOGIN = "rajultandi"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GH = shutil.which("gh") or r"C:\Program Files\GitHub CLI\gh.exe"
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Consolas,'Liberation Mono',monospace"
W = 520
GREEN, AMBER, BLUE, MUTED = "#3fb950", "#d29922", "#58a6ff", "#8b949e"
LANG = {"Python": "#3572A5", "JavaScript": "#f1e05a", "TypeScript": "#3178c6", "Go": "#00ADD8",
        "Java": "#b07219", "Rust": "#dea584"}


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
                           "repository,number,title,state")
             if not p["repository"]["nameWithOwner"].startswith(LOGIN + "/")
             and p["state"] in ("open", "merged")]
    repos = {}
    for p in items:
        repos.setdefault(p["repository"]["nameWithOwner"], []).append(p)
    meta = {r: gh("api", f"repos/{r}") for r in repos}
    order = sorted(repos, key=lambda r: (not any(p["state"] == "merged" for p in repos[r]),
                                         -meta[r]["stargazers_count"]))
    return items, [(r, repos[r], meta[r]) for r in order]


def pill(x, y, merged):
    color, label, w = (GREEN, "MERGED", 70) if merged else (AMBER, "IN REVIEW", 84)
    cls = "pm" if merged else "pr"
    return (f'<rect class="{cls}" x="{x}" y="{y - 15}" width="{w}" height="21" rx="10.5" '
            f'fill="{color}" fill-opacity=".15" stroke="{color}" stroke-opacity=".6"/>'
            f'<text x="{x + w / 2}" y="{y}" class="pl" fill="{color}" text-anchor="middle">{label}</text>')


def contributions(items, repos):
    merged = sum(p["state"] == "merged" for p in items)
    total = len(items)
    pad, cw = 16, W - 32
    y = 160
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
                        f'{escape(clip(clean(p["title"]), 34 if mg else 32))}</text>')
        lx = 16 + 8 * len(st) + 30
        meta = (f'<text x="16" y="56" class="meta">★ {st}</text>'
                + (f'<circle cx="{lx}" cy="51" r="5" fill="{LANG.get(lang, MUTED)}"/>'
                   f'<text x="{lx + 10}" y="56" class="meta">{escape(lang)}</text>' if lang else "")
                + f'<text x="{cw - 16}" y="56" class="meta" text-anchor="end">{len(ps)} PR{"s" if len(ps) > 1 else ""}</text>')
        cards.append(
            f'<g transform="translate({pad},{y})"><g class="card" style="animation-delay:{0.6 + i * 0.1:.2f}s">'
            f'<rect width="{cw}" height="{h}" rx="14" fill="#161b22" stroke="{GREEN if any_m else "#30363d"}" stroke-opacity="{0.7 if any_m else 1}"/>'
            f'<rect x="0" y="14" width="4" height="{h - 28}" rx="2" fill="{GREEN if any_m else AMBER}"/>'
            f'<text x="16" y="32" class="repo">{escape(repo)}</text>{meta}'
            + "".join(rows) + "</g></g>")
        y += h + 12
    H = y + 6
    bw = W - 32
    mw = bw * merged / total
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<style>
text{{font-family:{FONT};fill:#e6edf3}}
.h{{font-size:22px;font-weight:800}}
.big{{font-size:30px;font-weight:800}}
.lbl{{font-size:12px;fill:{MUTED};font-weight:700;letter-spacing:.6px}}
.repo{{font-size:17px;font-weight:700;fill:{BLUE}}}
.meta{{font-size:13px;fill:{MUTED}}}
.num{{font-size:14px;font-family:{MONO};fill:{MUTED}}}
.t{{font-size:14px;fill:#c9d1d9}}
.pl{{font-size:11px;font-weight:800;letter-spacing:.6px}}
.card{{animation:rise .6s ease-out both}}
@keyframes rise{{from{{opacity:0;transform:translateY(16px)}}}}
.bar{{transform-box:fill-box;transform-origin:left;animation:grow 1.4s cubic-bezier(.2,.8,.2,1) .3s both}}
@keyframes grow{{from{{transform:scaleX(0)}}}}
.pm{{animation:glow 2.6s ease-in-out infinite}}
@keyframes glow{{50%{{fill-opacity:.35}}}}
.pr{{animation:pulse 2.6s ease-in-out infinite}}
@keyframes pulse{{50%{{stroke-opacity:.15}}}}
@media (prefers-reduced-motion:reduce){{.card,.bar,.pm,.pr{{animation:none}}}}
</style>
<rect width="{W}" height="{H}" rx="18" fill="#0d1117"/>
<text x="16" y="38" class="h">Open-source contributions</text>
<g class="card" style="animation-delay:.1s"><text x="16" y="86" class="big" fill="{GREEN}">{merged}</text><text x="16" y="106" class="lbl">MERGED</text></g>
<g class="card" style="animation-delay:.2s"><text x="150" y="86" class="big" fill="{AMBER}">{total - merged}</text><text x="150" y="106" class="lbl">IN REVIEW</text></g>
<g class="card" style="animation-delay:.3s"><text x="300" y="86" class="big" fill="{BLUE}">{len(repos)}</text><text x="300" y="106" class="lbl">PROJECTS</text></g>
<rect x="16" y="124" width="{bw}" height="10" rx="5" fill="#21262d"/>
<rect class="bar" x="16" y="124" width="{bw}" height="10" rx="5" fill="{AMBER}"/>
<rect class="bar" x="16" y="124" width="{mw:.1f}" height="10" rx="5" fill="{GREEN}"/>
{"".join(cards)}
</svg>
'''


def header(items, n_repos):
    merged = sum(p["state"] == "merged" for p in items)
    lines = ["Full Stack & AI Engineer",
             "Fixing bugs in open-source dev tools",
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
            f'<clipPath id="c{i}"><rect x="0" y="92" height="36" width="{W if i == 0 else 0}">'
            f'<animate attributeName="width" dur="{total}s" repeatCount="indefinite" '
            f'keyTimes="0;{e(a)};{e(a + 1.1 / total)};{e(b - 0.05 / total)};{e(b)};1" '
            f'values="0;0;{W};{W};0;0"/></rect></clipPath>'
            f'<text x="28" y="118" class="sub" clip-path="url(#c{i})">{escape(s)}</text>')
    chip = lambda x, w, n, label, c: (
        f'<rect x="{x}" y="148" width="{w}" height="34" rx="17" fill="{c}" fill-opacity=".12" stroke="{c}" stroke-opacity=".5"/>'
        f'<text x="{x + w / 2}" y="170" class="chip" text-anchor="middle"><tspan fill="{c}" font-weight="800">{n}</tspan> {label}</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="206" viewBox="0 0 {W} 206">
<defs>
<linearGradient id="n" x1="0" x2="1"><stop offset="0" stop-color="#58a6ff"/><stop offset=".5" stop-color="#bc8cff"/><stop offset="1" stop-color="#3fb950"/>
<animate attributeName="x1" values="0;-1;0" dur="8s" repeatCount="indefinite"/><animate attributeName="x2" values="1;2;1" dur="8s" repeatCount="indefinite"/></linearGradient>
<filter id="blur" x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="30"/></filter>
<clipPath id="card"><rect width="{W}" height="206" rx="18"/></clipPath>
</defs>
<style>
text{{font-family:{FONT}}}
.name{{font-size:36px;font-weight:800}}
.hi{{font-size:16px;fill:{MUTED};font-weight:600}}
.sub{{font-size:19px;fill:#e6edf3;font-family:{MONO}}}
.chip{{font-size:14px;fill:#c9d1d9}}
.cur{{animation:b 1s steps(1) infinite}}@keyframes b{{50%{{opacity:0}}}}
.o1{{animation:f1 12s ease-in-out infinite}}@keyframes f1{{50%{{transform:translate(120px,40px)}}}}
.o2{{animation:f2 14s ease-in-out infinite}}@keyframes f2{{50%{{transform:translate(-140px,-30px)}}}}
@media (prefers-reduced-motion:reduce){{.cur,.o1,.o2{{animation:none}}}}
</style>
<g clip-path="url(#card)">
<rect width="{W}" height="206" fill="#0d1117"/>
<circle class="o1" cx="80" cy="40" r="90" fill="#58a6ff" opacity=".28" filter="url(#blur)"/>
<circle class="o2" cx="440" cy="170" r="100" fill="#bc8cff" opacity=".25" filter="url(#blur)"/>
</g>
<rect x=".5" y=".5" width="{W - 1}" height="205" rx="18" fill="none" stroke="#30363d"/>
<text x="28" y="40" class="hi">Hi there, I'm</text>
<text x="28" y="80" class="name" fill="url(#n)">Rajul Tandi</text>
{"".join(parts)}
<rect x="18" y="100" width="3" height="22" rx="1.5" fill="#58a6ff" class="cur"/>
{chip(28, 136, merged, "merged PRs", GREEN)}
{chip(174, 150, len(items) - merged, "PRs in review", AMBER)}
{chip(334, 158, n_repos, "OSS projects", BLUE)}
</svg>
'''


if __name__ == "__main__":
    assert clean("fix(ui): keep it") == "Keep it" and clean("fix!: Correct x") == "Correct x"
    items, repos = data()
    assert items, "no PRs found"
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    for name, svg in (("header.svg", header(items, len(repos))),
                      ("contributions.svg", contributions(items, repos))):
        with open(os.path.join(ROOT, "assets", name), "w", encoding="utf-8", newline="\n") as f:
            f.write(svg)
    print(len(items), "PRs in", len(repos), "repos")
