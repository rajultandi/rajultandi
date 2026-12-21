<p align="center"><img src="assets/header.svg" alt="Hi, I'm Rajul Tandi: Full Stack & AI Engineer" width="520"></p>

<p align="center"><b>Full Stack & AI Engineer</b> · B.Tech CS, LNCT Bhopal (2026)<br>Bhopal, India · open to relocation and remote</p>

I build developer tools around AI coding agents, and I fix bugs upstream in the open-source tools I use:
bundlers, formatters, API clients, CSS tooling and AI agent apps.

### 🌍 Open source

<p align="center"><img src="assets/contributions.svg" alt="Open-source contributions: merged and in-review pull requests by project" width="520"></p>

✅ **[7 merged](https://github.com/search?type=pullrequests&q=is%3Apr+author%3Arajultandi+is%3Amerged+-user%3Arajultandi)** · 🟡 **[22 in review](https://github.com/search?type=pullrequests&q=is%3Apr+author%3Arajultandi+is%3Aopen+-user%3Arajultandi)** across 14 projects. Every PR comes with a regression test.

<details>
<summary><b>What each PR fixes</b></summary>

**Merged**

| Project | PR | Fix |
|---|---|---|
| [react/metro](https://github.com/react/metro) · React Native bundler | ✅ [#2465](https://github.com/react/metro/pull/2465) · [#2495](https://github.com/react/metro/pull/2495) | `import {'a-b' as x}` (string module names) no longer crashes the import/export transform; memoized inline requires no longer read an unset value from class fields |
| [google/go-github](https://github.com/google/go-github) · Go client for the GitHub API | ✅ [#4812](https://github.com/google/go-github/pull/4812) | Wrong JSON tag (`member_url` vs `members_url`) left `EnterpriseTeam.MembersURL` always empty |
| [career-ops](https://github.com/career-ops-hq/career-ops) · AI job search agent | ✅ [#9418](https://github.com/career-ops-hq/career-ops/pull/9418) · [#9673](https://github.com/career-ops-hq/career-ops/pull/9673) | CV fact check no longer keeps a group's closing bracket on the last skill, which wrongly blocked real skills; Lever links with an array-style `lever-source[]` tracking param now match the saved posting |
| [postcss](https://github.com/postcss/postcss) · CSS transformer | ✅ [#2242](https://github.com/postcss/postcss/pull/2242) | With `map.absolute`, a previous source map was never applied, so the result map lost the original sources |
| [repowise](https://github.com/repowise-dev/repowise) · code index for AI coding agents | ✅ [#7557](https://github.com/repowise-dev/repowise/pull/7557) | Multi-token hook commands keep their quoting on Windows by running through Git Bash |

**In review**

| Project | PR | Fix |
|---|---|---|
| [google/go-github](https://github.com/google/go-github) | 🟡 [#4818](https://github.com/google/go-github/pull/4818) · [#4819](https://github.com/google/go-github/pull/4819) · [#4820](https://github.com/google/go-github/pull/4820) | Backfill scan field read the wrong JSON key (`pattern_slug` vs `pattern_name`); RubyGems package metadata from webhooks was never decoded; a repo's code security configuration status (`status`, tagged `state`) was always nil |
| [slack-go/slack](https://github.com/slack-go/slack) | 🟡 [#1798](https://github.com/slack-go/slack/pull/1798) | Huddle recording `NoteTaking` was tagged `note_taking` while Slack sends `notetaking`, so it was always false |
| [pipecat](https://github.com/pipecat-ai/pipecat) | 🟡 [#7570](https://github.com/pipecat-ai/pipecat/pull/7570) | One binary message that isn't UTF-8 (such as a protobuf frame) disconnected the RTVI client instead of being dropped with a warning |
| [microsoft/typespec](https://github.com/microsoft/typespec) | 🟡 [#12884](https://github.com/microsoft/typespec/pull/12884) · [#12885](https://github.com/microsoft/typespec/pull/12885) | Formatter crash on a comment between a member name and its value; stray blank line and extra indent for unions in decorator arguments |
| [react/metro](https://github.com/react/metro) | 🟡 [#2464](https://github.com/react/metro/pull/2464) · [#2463](https://github.com/react/metro/pull/2463) | Constant folding removed block-declared functions used outside the block; SVG size read `<svg>` tags inside XML comments |
| [docling-serve](https://github.com/docling-project/docling-serve) | 🟡 [#848](https://github.com/docling-project/docling-serve/pull/848) · [#849](https://github.com/docling-project/docling-serve/pull/849) · [#850](https://github.com/docling-project/docling-serve/pull/850) | "Copy as curl" broke for file names with commas or semicolons, and for option values starting with `<` or `@`; removing a file with Enter or Space also opened the file picker |
| [llm-d-inference-sim](https://github.com/llm-d/llm-d-inference-sim) | 🟡 [#1102](https://github.com/llm-d/llm-d-inference-sim/pull/1102) | LoRA load and unload now return vLLM's success message instead of an empty body |
| [microsoft-planner-mcp](https://github.com/aixolotl/microsoft-planner-mcp) | 🟡 [#98](https://github.com/aixolotl/microsoft-planner-mcp/pull/98) · [#99](https://github.com/aixolotl/microsoft-planner-mcp/pull/99) | Task filters that group conditions with parentheses raised an error; a doubled quote (`'O''Brien'`) cut the rest of the filter |
| [ai-job-search](https://github.com/ai-job-search-dev/ai-job-search) | 🟡 [#971](https://github.com/ai-job-search-dev/ai-job-search/pull/971) · [#975](https://github.com/ai-job-search-dev/ai-job-search/pull/975) | Posting guard now hides text styled to be invisible (background-coloured text, `content-visibility`, `filter: opacity(0)`, `overflow: clip`) |
| [paperclip](https://github.com/paperclipai/paperclip) | 🟡 [#26477](https://github.com/paperclipai/paperclip/pull/26477) | Side panel kept losing its tab's scroll position when left through the launcher |
| [Understand-Anything](https://github.com/KnowifyLab/Understand-Anything) | 🟡 [#884](https://github.com/KnowifyLab/Understand-Anything/pull/884) | TOML reader treated `[` lines inside multi-line arrays and strings as section headers |
| [repowise](https://github.com/repowise-dev/repowise) | 🟡 [#7585](https://github.com/repowise-dev/repowise/pull/7585) · [#7816](https://github.com/repowise-dev/repowise/pull/7816) · [#7818](https://github.com/repowise-dev/repowise/pull/7818) | Extract Helper no longer suggests a helper for a run of annotated JPA fields; PHP methods and TypeScript arrow functions keep their declared return type in signatures |

</details>

### 💡 What these fixes taught me

- **Spec corners break tools first.** String module names in imports and function declarations inside blocks are valid JavaScript that most code never uses, so bundler transforms rarely get tested on them.
- **Comments are the hardest part of a formatter.** Both typespec bugs only show up when a comment sits somewhere unusual.
- **Line-by-line parsing breaks on multi-line values.** A `[` at the start of a line is only a TOML section header outside arrays and strings.
- **One-character typos can hide for a long time.** A wrong JSON tag fails silently: the field just stays empty. Fixing it in a public Go API is a breaking change.
- **There are many ways to hide text with CSS.** Colour, opacity, visibility and clipping each need their own check.
- **Shell-facing strings need more than quotes.** curl reads `<` and `@` at the start of a form value as "load a file", so a copied command can break even when it's quoted.
- **Keyboard events bubble even when clicks don't.** Stopping a click doesn't stop the keydown, so a button inside a drop zone also triggered the drop zone.
- **A simulator is only as good as its fidelity.** Clients that test against a fake vLLM need the same response bodies, not just the same status codes.
- **Grammars have nodes you forget.** A parenthesized group is its own node in an OData filter tree, and the evaluator never handled it.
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
