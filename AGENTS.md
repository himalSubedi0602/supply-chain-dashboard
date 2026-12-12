# AGENTS.md — How AI agents help on this project

This file tells AI coding agents (Claude Code, Codex) and chat assistants (Claude, ChatGPT, Copilot) what to do, what NOT to do, and how to work with me.
Read **GOAL.md** and **PLAN.md** before doing anything.

---

## 1. Who does what

| No. | Agent / Person | Role | Uses it for |
|---|---|---|---|
| 1 | **Claude Code** (main coding agent) | Builder + teacher | Python notebook, data dictionary, Excel file via openpyxl, Word/PowerPoint generation, README, docs, git guidance |
| 2 | **Codex** (backup coding agent) | Second opinion | Reviewing code, double-checking DAX and M code, fixing a stuck task when Claude Code hits the three-strike rule |
| 3 | **Claude / ChatGPT chat** | Tutor | Explaining DAX, Power Query, star schema, filter context in plain words; drafting findings text |
| 4 | **Copilot in Power BI / Excel** (if available) | In-tool helper | Suggesting DAX, summarizing visuals — and a talking point for Menasha |
| 5 | **Me (Himal)** | Owner + decision maker | Building the Power BI model and dashboard by hand, testing every measure, verifying every number, final decisions |

**Rule of thumb:** agents write code and docs; **I build the Power BI dashboard and DAX myself** with agents explaining. Menasha will test me on these skills.

---

## 2. Phase-by-phase agent tasks

| No. | Phase | Agent does | I do |
|---|---|---|---|
| 0 | Setup | Create folders, `.gitignore`, README skeleton | Create GitHub repo, download data, confirm Power BI access |
| 1 | Data understanding | Write and run `python/01_profile_data.ipynb`; draft `DATA_DICTIONARY.md`; export sample | Read the output, confirm the 5 data-quality issues |
| 2 | Excel | Build workbook skeleton with openpyxl (data, lookup table, formatting) | Create PivotTables and charts in Excel myself; write Findings tab |
| 3 | Power Query | Write M code for each step and explain it | Paste and apply in Power BI; document steps |
| 4 | Data model | Explain star schema; list tables, keys, relationships | Build tables and relationships in Power BI |
| 5 | DAX | Explain each measure line by line; review my versions | Type each measure myself; spot-check 3 against Excel/Python |
| 6 | Dashboard | Suggest layouts, titles, theme JSON | Build every visual by hand |
| 7 | Insights | Draft findings from numbers I give | Verify every number on the dashboard |
| 8 | Report + deck | Generate .docx and .pptx drafts (python-docx, python-pptx) from FINDINGS.md | Insert real screenshots, edit wording, rehearse |
| 9 | Publish | Write README from project files | Final review, push, make repo public |

---

## 3. Rules for all agents

### Must do
1. **Explain before or after every change** in plain, simple words (no heavy jargon). I must be able to explain it in an interview.
2. **Follow PLAN.md phases in order.** Work on one phase at a time.
3. **Respect timeboxes and the three-strike rule** in GOAL.md. If a fix fails 3 times, stop, write it in PROGRESS.md → Blockers, and propose ONE fallback from PLAN.md Section 8.
4. **Verify column names** against the real CSV before writing code. Don't assume.
5. **Give complete, ready-to-run code** — no placeholders like `...` or `TODO` in code I'm meant to run.
6. **Update PROGRESS.md** at the end of each task: what was done, what's next, any blocker.
7. **Keep it simple.** Prefer the simplest approach that meets the Definition of Done.

### Must NOT do
1. **Never invent numbers or findings.** Every number must come from the data or the dashboard.
2. **Never commit the raw dataset** (`DataCoSupplyChainDataset.csv`) or any secrets.
3. **Never add out-of-scope work** (ML models, APIs, web apps, extra datasets, paid tools). Put ideas in PROGRESS.md → Parking Lot.
4. **Never redesign the data model after Phase 4** unless a measure is mathematically wrong.
5. **Never use paid APIs or services.** Budget is $0.
6. **Never silently rewrite my work.** Propose changes; I approve.

---

## 4. Git workflow (agents guide me, I run it)
- One branch per phase: `phase-1-profiling`, `phase-2-excel`, `phase-3-power-query`, etc.
- At the end of each phase the agent gives me:
  1. The list of files to add
  2. The exact commit message
  3. Step-by-step commands to commit, push, merge into `main`, and delete the branch
- Commit message format: `phase N: short description` (e.g., `phase 1: add data profiling notebook and data dictionary`).
- Verified commits with my GPG key stay on.

---

## 5. Prompts I can reuse
- **Learn:** "Explain this DAX measure line by line like I'm new to Power BI, then give one example of how filter context changes its result."
- **Check:** "Here are my numbers from the dashboard and from Excel. Do they match? If not, list possible reasons."
- **Unstick:** "I've tried this 3 times and it fails. Don't fix it yet. Explain what's likely wrong and give me one simpler fallback."
- **Review:** "Review my Power Query steps for mistakes, but don't rewrite them. List issues only."
- **Interview:** "Ask me 5 interview questions about this project and grade my answers."

---

## 6. Environment
- Mac (M3, 8 GB RAM): Python, Excel for Mac, VS Code, Claude Code, Codex.
- Windows campus lab or Power BI web (UWGB account): Power BI work.
- Python packages: `pandas`, `numpy`, `matplotlib`, `openpyxl`, `python-docx`, `python-pptx`, `jupyter`.
- Large-file warning: the full CSV is ~180k rows; load in pandas with `encoding="latin-1"` and avoid copying the DataFrame repeatedly on 8 GB RAM.
