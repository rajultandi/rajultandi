"""Rebuild assets/header.svg and assets/contributions.svg from live PR data.

Run: python scripts/build_svgs.py   (needs the GitHub CLI `gh`, logged in)
"""
import json
import os
import shutil
import subprocess
from html import escape

LOGIN = "rajultandi"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GH = shutil.which("gh") or r"C:\Program Files\GitHub CLI\gh.exe"
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Consolas,'Liberation Mono',monospace"


def prs():
    out = subprocess.run(
        [GH, "search", "prs", "--author", LOGIN, "--limit", "200", "--json",
         "repository,number,title,state,createdAt"],
        capture_output=True, text=True, encoding="utf-8", check=True).stdout
    items = [p for p in json.loads(out)
             if not p["repository"]["nameWithOwner"].startswith(LOGIN + "/")
             and p["state"] in ("open", "merged")]
    repos = {}
    for p in items:
        repos.setdefault(p["repository"]["nameWithOwner"], []).append(p)
    # repos with merged PRs first, then most recent activity
    def key(kv):
        ps = kv[1]
        return (-sum(p["state"] == "merged" for p in ps), max(p["createdAt"] for p in ps))
    ordered = sorted(repos.items(), key=key)
    merged_first = [kv for kv in ordered if any(p["state"] == "merged" for p in kv[1])]
    rest = sorted([kv for kv in ordered if kv not in merged_first],
                  key=lambda kv: max(p["createdAt"] for p in kv[1]), reverse=True)
    return items, merged_first + rest


def clip(s, n):
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def contributions(items, repos):
    merged = sum(p["state"] == "merged" for p in items)
    open_ = sum(p["state"] == "open" for p in items)
    W, PAD, COLW, GAP = 880, 24, 404, 24
    ROW = 26
    y0 = 150
    cols = [y0, y0]
    cards = []
    for i, (repo, ps) in enumerate(repos):
        c = 0 if cols[0] <= cols[1] else 1
        x, y = PAD + c * (COLW + GAP), cols[c]
        h = 52 + ROW * len(ps)
        cols[c] += h + 16
        ps = sorted(ps, key=lambda p: (p["state"] != "merged", -p["number"]))
        any_merged = any(p["state"] == "merged" for p in ps)
        rows = []
        for j, p in enumerate(ps):
            m = p["state"] == "merged"
            ry = 56 + j * ROW
            color = "#3fb950" if m else "#d29922"
            label = "merged" if m else "in review"
            rows.append(
                f'<circle class="{"dm" if m else "dr"}" cx="22" cy="{ry - 4}" r="5" fill="{color}"/>'
                f'<text x="36" y="{ry}" class="num">#{p["number"]}</text>'
                f'<text x="{36 + 9 * (len(str(p["number"])) + 1) + 8}" y="{ry}" class="t">{escape(clip(p["title"], 34))}</text>'
                f'<text x="{COLW - 16}" y="{ry}" class="st" fill="{color}" text-anchor="end">{label}</text>')
        border = "#3fb950" if any_merged else "#30363d"
        cards.append(
            f'<g transform="translate({x},{y})"><g class="card" style="animation-delay:{0.35 + i * 0.12:.2f}s">'
            f'<rect width="{COLW}" height="{h}" rx="12" fill="#161b22" stroke="{border}" stroke-opacity="{0.9 if any_merged else 1}"/>'
            f'<text x="16" y="30" class="repo">{escape(repo)}</text>'
            + "".join(rows) + "</g></g>")
    H = max(cols) + 8
    stat = lambda x, n, label, color, d: (
        f'<g transform="translate({x},100)"><g class="card" style="animation-delay:{d}s">'
        f'<text class="big" fill="{color}">{n}</text><text y="22" class="lbl">{label}</text></g></g>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<style>
text{{font-family:{FONT};fill:#e6edf3}}
.title{{font-size:20px;font-weight:700}}
.big{{font-size:34px;font-weight:800;font-family:{FONT}}}
.lbl{{font-size:13px;fill:#8b949e}}
.repo{{font-size:15px;font-weight:600;fill:#58a6ff}}
.num{{font-size:13px;font-family:{MONO};fill:#8b949e}}
.t{{font-size:13px;fill:#c9d1d9}}
.st{{font-size:12px;font-weight:600}}
.card{{opacity:0;animation:rise .7s ease-out both}}
@keyframes rise{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1}}}}
.dm{{animation:glow 2.4s ease-in-out infinite}}
.dr{{animation:blink 2.4s ease-in-out infinite}}
@keyframes glow{{50%{{r:7px;opacity:.75}}}}
@keyframes blink{{50%{{opacity:.35}}}}
@media (prefers-reduced-motion:reduce){{.card,.dm,.dr{{animation:none;opacity:1}}}}
</style>
<rect width="{W}" height="{H}" rx="16" fill="#0d1117"/>
<text x="{PAD}" y="40" class="title">Open-source contributions</text>
{stat(PAD, merged, "merged", "#3fb950", 0.05)}
{stat(PAD + 150, open_, "in review", "#d29922", 0.15)}
{stat(PAD + 300, len(repos), "projects", "#58a6ff", 0.25)}
{"".join(cards)}
</svg>
'''


def header(items):
    merged = sum(p["state"] == "merged" for p in items)
    open_ = sum(p["state"] == "open" for p in items)
    lines = ["Full Stack & AI Engineer",
             "I fix bugs in open-source developer tools",
             f"{merged} PRs merged · {open_} in review · Python, TypeScript, Go",
             "Open to AI / Full Stack roles · relocation or remote"]
    slot, n = 3.5, len(lines)
    total = slot * n
    parts = []
    for i, s in enumerate(lines):
        a, b = i * slot / total, (i + 1) * slot / total
        e = lambda t: f"{t:.4f}"
        # each line types in, holds, then hides until its next turn
        parts.append(
            f'<clipPath id="c{i}"><rect x="0" y="80" height="40" width="0">'
            f'<animate attributeName="width" dur="{total}s" repeatCount="indefinite" '
            f'keyTimes="0;{e(a)};{e(a + 1.2 / total)};{e(b - 0.05 / total)};{e(b)};1" '
            f'values="0;0;860;860;0;0"/></rect></clipPath>'
            f'<text x="40" y="108" class="sub" clip-path="url(#c{i})">{escape(s)}</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="150" viewBox="0 0 880 150">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#0d1117"/><stop offset="1" stop-color="#161b33"/></linearGradient>
<linearGradient id="n" x1="0" x2="1"><stop offset="0" stop-color="#58a6ff"/><stop offset=".5" stop-color="#bc8cff"/><stop offset="1" stop-color="#3fb950"/>
<animate attributeName="x1" values="0;-1;0" dur="8s" repeatCount="indefinite"/><animate attributeName="x2" values="1;2;1" dur="8s" repeatCount="indefinite"/></linearGradient>
</defs>
<style>
text{{font-family:{FONT}}}
.name{{font-size:40px;font-weight:800}}
.sub{{font-size:20px;fill:#c9d1d9;font-family:{MONO}}}
.cur{{animation:b 1s steps(1) infinite}}@keyframes b{{50%{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.cur{{animation:none}}}}
</style>
<rect width="880" height="150" rx="16" fill="url(#g)"/>
<text x="40" y="62" class="name" fill="url(#n)">Hi, I'm Rajul Tandi</text>
{"".join(parts)}
<rect x="24" y="90" width="4" height="22" rx="2" fill="#58a6ff" class="cur"/>
</svg>
'''


if __name__ == "__main__":
    items, repos = prs()
    assert items, "no PRs found"
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    for name, svg in (("header.svg", header(items)), ("contributions.svg", contributions(items, repos))):
        with open(os.path.join(ROOT, "assets", name), "w", encoding="utf-8", newline="\n") as f:
            f.write(svg)
    print(len(items), "PRs in", len(repos), "repos")
