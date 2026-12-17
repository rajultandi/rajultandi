# Hi, I'm Rajul Tandi 👋

**Full Stack & AI Engineer** · B.Tech Computer Science, LNCT Bhopal (2026) · Bhopal, India · open to relocation and remote

I build developer tools around AI coding agents, and I contribute fixes upstream to the open-source AI tools I use.
My agents scout real issues, reproduce bugs, write the fix with a test, and prove it on video before a human approves anything.

### 🔧 Featured projects

**[sde-harness](https://github.com/rajultandi/sde-harness)**: a Claude Code plugin that makes an AI agent work like a careful open-source contributor
- Python scout that ranks repos and issues from GitHub API data (outside-PR merge rate, stars, issue freshness)
- Drives the real app in Chrome over the DevTools Protocol and renders narrated, captioned before/after videos with Node.js + ffmpeg
- Human approval gate on every outward step (push, PR, submit)

**Resume-as-code pipeline**: one master CV in YAML, rendered into tailored PDFs per application
- Python build script that deep-merges per-role overrides and filters sections by tag (RenderCV / Typst)
- Reproducible builds with Docker Compose and `uv` lockfiles

### 🌍 Open source

I fix real bugs in AI developer tools. I look for repos that merge outside contributors' PRs, pick an unclaimed issue,
reproduce it in the running product, fix it with a regression test, and attach before/after video evidence to the PR.

✅ **[Merged](https://github.com/search?type=pullrequests&q=is%3Apr+author%3Arajultandi+is%3Amerged+-user%3Arajultandi)** · 🟡 **[In review](https://github.com/search?type=pullrequests&q=is%3Apr+author%3Arajultandi+is%3Aopen+-user%3Arajultandi)**

| Project | Status | Fix |
|---|---|---|
| [repowise](https://github.com/repowise-dev/repowise) · code index for AI coding agents | ✅ [#7557](https://github.com/repowise-dev/repowise/pull/7557) merged | Multi-token hook commands keep their quoting on Windows by running through Git Bash; unit tests added |
| [marimo](https://github.com/marimo-team/marimo) · reactive Python notebook | 🟡 [#12423](https://github.com/marimo-team/marimo/pull/12423) in review | LaTeX math no longer shows `amp;` in ipynb/PDF export; regression test added |

**[marimo-team/marimo#12423](https://github.com/marimo-team/marimo/pull/12423)**: fix PDF export showing `amp;` in LaTeX math (issue [#12421](https://github.com/marimo-team/marimo/issues/12421))
- Reproduced the bug in the running marimo editor, traced it to HTML entities being escaped twice on the ipynb/PDF export path
- Fixed it in `from_ir.py` with a regression test (108 tests passing), with before/after evidence

[![Walkthrough: issue → reproduce → fix → verified PDF → PR (sound on)](contributions/marimo-12423.png)](contributions/marimo-12423.mp4)

*▶ Click to watch the narrated walkthrough: issue → reproduce in the editor → fix → verified export → PR (1.5 min, sound on).*

### 🛠️ Tech I work with

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-339933?logo=nodedotjs&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black)
![C++](https://img.shields.io/badge/C++-00599C?logo=cplusplus&logoColor=white)
![Bash](https://img.shields.io/badge/Bash-4EAA25?logo=gnubash&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?logo=git&logoColor=white)
![GitHub CLI](https://img.shields.io/badge/GitHub_CLI-181717?logo=github&logoColor=white)
![Google Cloud](https://img.shields.io/badge/Google_Cloud-4285F4?logo=googlecloud&logoColor=white)
![Claude](https://img.shields.io/badge/Claude_Code-D97757?logo=anthropic&logoColor=white)

AI agents & LLM tooling · Browser automation (CDP) · DBMS & SQL · DNS, hosting & cloud basics

### 📫 Reach me

[![LinkedIn](https://img.shields.io/badge/LinkedIn-rajultandi-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/rajultandi/)
[![Email](https://img.shields.io/badge/Email-rajultandi@gmail.com-EA4335?logo=gmail&logoColor=white)](mailto:rajultandi@gmail.com)

💼 Open to **Full Stack / AI / GenAI Engineer** roles, available immediately.
