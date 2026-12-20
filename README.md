<img src="assets/header.svg" alt="Hi, I'm Rajul Tandi: Full Stack & AI Engineer" width="100%">

**Full Stack & AI Engineer** · B.Tech Computer Science, LNCT Bhopal (2026) · Bhopal, India · open to relocation and remote

I build developer tools around AI coding agents, and I fix bugs upstream in the open-source tools I use:
bundlers, formatters, API clients and AI agent apps.

### 🌍 Open source

✅ **[3 merged](https://github.com/search?type=pullrequests&q=is%3Apr+author%3Arajultandi+is%3Amerged+-user%3Arajultandi)** · 🟡 **[12 in review](https://github.com/search?type=pullrequests&q=is%3Apr+author%3Arajultandi+is%3Aopen+-user%3Arajultandi)** across 10 projects. Every PR comes with a regression test.

<img src="assets/contributions.svg" alt="Open-source contributions: merged and in-review pull requests by project" width="100%">

<details>
<summary><b>What each PR fixes</b></summary>

**Merged**

| Project | PR | Fix |
|---|---|---|
| [react/metro](https://github.com/react/metro) · React Native bundler | ✅ [#2465](https://github.com/react/metro/pull/2465) | `import {'a-b' as x}` (string module names) no longer crashes the import/export transform |
| [career-ops](https://github.com/career-ops-hq/career-ops) · AI job search agent | ✅ [#9418](https://github.com/career-ops-hq/career-ops/pull/9418) | CV fact check no longer keeps a group's closing bracket on the last skill, which wrongly blocked real skills |
| [repowise](https://github.com/repowise-dev/repowise) · code index for AI coding agents | ✅ [#7557](https://github.com/repowise-dev/repowise/pull/7557) | Multi-token hook commands keep their quoting on Windows by running through Git Bash |

**In review**

| Project | PR | Fix |
|---|---|---|
| [google/go-github](https://github.com/google/go-github) | 🟡 [#4812](https://github.com/google/go-github/pull/4812) | Wrong JSON tag (`member_url` vs `members_url`) left `EnterpriseTeam.MembersURL` always empty |
| [microsoft/typespec](https://github.com/microsoft/typespec) | 🟡 [#12884](https://github.com/microsoft/typespec/pull/12884) · [#12885](https://github.com/microsoft/typespec/pull/12885) | Formatter crash on a comment between a member name and its value; stray blank line and extra indent for unions in decorator arguments |
| [react/metro](https://github.com/react/metro) | 🟡 [#2464](https://github.com/react/metro/pull/2464) · [#2463](https://github.com/react/metro/pull/2463) | Constant folding removed block-declared functions used outside the block; SVG size read `<svg>` tags inside XML comments |
| [docling-serve](https://github.com/docling-project/docling-serve) | 🟡 [#848](https://github.com/docling-project/docling-serve/pull/848) | "Copy as curl" broke for file names with commas or semicolons |
| [ai-job-search](https://github.com/ai-job-search-dev/ai-job-search) | 🟡 [#971](https://github.com/ai-job-search-dev/ai-job-search/pull/971) · [#975](https://github.com/ai-job-search-dev/ai-job-search/pull/975) | Posting guard now hides text styled to be invisible (background-coloured text, `content-visibility`, `filter: opacity(0)`, `overflow: clip`) |
| [paperclip](https://github.com/paperclipai/paperclip) | 🟡 [#26477](https://github.com/paperclipai/paperclip/pull/26477) | Side panel kept losing its tab's scroll position when left through the launcher |
| [Understand-Anything](https://github.com/KnowifyLab/Understand-Anything) | 🟡 [#884](https://github.com/KnowifyLab/Understand-Anything/pull/884) | TOML reader treated `[` lines inside multi-line arrays and strings as section headers |
| [repowise](https://github.com/repowise-dev/repowise) | 🟡 [#7585](https://github.com/repowise-dev/repowise/pull/7585) | Extract Helper no longer suggests a helper for a run of annotated JPA fields |
| [marimo](https://github.com/marimo-team/marimo) | 🟡 [#12423](https://github.com/marimo-team/marimo/pull/12423) | LaTeX math no longer shows `amp;` in ipynb/PDF export |

</details>

### 💡 What these fixes taught me

- **Spec corners break tools first.** String module names in imports and function declarations inside blocks are valid JavaScript that most code never uses, so bundler transforms rarely get tested on them.
- **Comments are the hardest part of a formatter.** Both typespec bugs only show up when a comment sits somewhere unusual.
- **Line-by-line parsing breaks on multi-line values.** A `[` at the start of a line is only a TOML section header outside arrays and strings.
- **One-character typos can hide for a long time.** A wrong JSON tag fails silently: the field just stays empty. Fixing it in a public Go API is a breaking change.
- **There are many ways to hide text with CSS.** Colour, opacity, visibility and clipping each need their own check.
- **Windows quoting differs from POSIX.** A command that works in Bash can lose its quoting on Windows unless it runs through the same shell.

### 🔧 Featured project

**Resume-as-code pipeline**: one master CV in YAML, rendered into tailored PDFs per application
- Python build script that deep-merges per-role overrides and filters sections by tag (RenderCV / Typst)
- Reproducible builds with Docker Compose and `uv` lockfiles

### 🛠️ Tech I work with

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-339933?logo=nodedotjs&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?logo=typescript&logoColor=white)
![Go](https://img.shields.io/badge/Go-00ADD8?logo=go&logoColor=white)
![C++](https://img.shields.io/badge/C++-00599C?logo=cplusplus&logoColor=white)
![Bash](https://img.shields.io/badge/Bash-4EAA25?logo=gnubash&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?logo=git&logoColor=white)
![Google Cloud](https://img.shields.io/badge/Google_Cloud-4285F4?logo=googlecloud&logoColor=white)
![Claude](https://img.shields.io/badge/Claude_Code-D97757?logo=anthropic&logoColor=white)

AI agents & LLM tooling · Browser automation (CDP) · DBMS & SQL · DNS, hosting & cloud basics

### 📫 Reach me

[![LinkedIn](https://img.shields.io/badge/LinkedIn-rajultandi-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/rajultandi/)
[![Email](https://img.shields.io/badge/Email-rajultandi@gmail.com-EA4335?logo=gmail&logoColor=white)](mailto:rajultandi@gmail.com)

💼 Open to **Full Stack / AI / GenAI Engineer** roles, available immediately.
