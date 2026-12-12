# PROGRESS.md — Daily tracker

Update this at the end of every work session (2 minutes). Agents update it too.

**Current phase:** Phase 0 — Setup
**Start date:** 2026-12-12
**Target finish:** Day 10 · **Hard stop:** Day 14

---

## Phase checklist
| No. | Phase | Timebox | Status | Done date |
|---|---|---|---|---|
| 0 | Setup | 1 hr | ◐ Doing | |
| 1 | Data understanding (Python) | 2 hrs | ☐ To Do | |
| 2 | Excel analysis | 4 hrs | ☐ To Do | |
| 3 | Power Query cleaning | 4 hrs | ☐ To Do | |
| 4 | Data model | 3 hrs | ☐ To Do | |
| 5 | DAX measures | 5 hrs | ☐ To Do | |
| 6 | Dashboard | 5 hrs | ☐ To Do | |
| 7 | Insights | 2 hrs | ☐ To Do | |
| 8 | Word report + PowerPoint | 4 hrs | ☐ To Do | |
| 9 | Publish | 1 hr | ☐ To Do | |

Status options: ☐ To Do · ◐ Doing · ☑ Done · ⚠ Blocked

---

## Daily log
| No. | Date | Hours | What I did | Next step | Blocker? |
|---|---|---|---|---|---|
| 1 | 2026-12-12 | | **Phase 0 started (Claude's part done).** Made the project folders, a private Python "toolbox", a data README, and made the .gitignore stricter. See *Phase 0 notes* below. | Himal: download the data, create GitHub repo, check Power BI | No |

---

## Phase notes (simple explanations)

### Phase 0 — Setup (2026-12-12)
**What we did, in simple words:**
- **Made the folders.** Like putting labeled boxes on a shelf before moving in: one box for data, one for Python, one for Excel, one for Power BI, one for the report, one for the slides.
- **Put a tiny empty file called `.gitkeep` in each empty folder.** Git (the tool that saves our project history) ignores empty boxes. The tiny file is like a sticky note saying "keep this box, it will fill up later."
- **Made a private Python toolbox (`.venv`).** Your Mac's Python was missing one tool (`openpyxl`, which writes Excel files). Instead of messing with the whole computer, we made a separate toolbox just for this project and put all the tools inside: pandas, numpy, matplotlib, openpyxl, python-docx, python-pptx, jupyter. *Technical term: virtual environment.*
- **Made the "do not pack" list stricter (`.gitignore`).** This list tells Git which files never to upload. Now it skips *every* big CSV in `data/` (the Kaggle download has more than one), except our small sample. It also skips secret files like `.env`. *Why:* the raw file is huge and belongs to someone else.
- **Wrote `data/README.md`.** A note that says where to download the data, since the data itself won't be on GitHub.

- **Data downloaded and checked (quick look).** The main file has 180,519 rows (one row = one item in an order) and 53 columns. There are 65,752 different orders. Dates run from Jan 2015 to Jan 2018. Column names match PLAN.md. The download also had 2 extra files: a column description file (useful) and website click logs (not needed).

**Challenges:**
- **The download landed in the wrong spot.** The data unzipped into an `archive/` folder in the main project folder, where our "do not pack" list didn't reach. If we had saved to Git then, we'd have tried to upload ~190 MB of someone else's data. Fix: moved all files into `data/`, which Git is told to ignore.
- Small surprise: `openpyxl` wasn't installed, fixed by the toolbox above.
- **Power BI Desktop doesn't run on a Mac.** It's like a game made only for PlayStation: our Mac is a different machine, so it can't run it directly. Options we found: (1) a campus computer or the university's "virtual desktop" (a Windows computer you use through the internet), (2) Power BI in the web browser (works on Mac, but some building tools may be missing), (3) a free "pretend Windows computer" inside the Mac (VMware Fusion + Windows 11 ARM; tight on our 8 GB of memory). Bonus: Excel for Mac has Power Query, so we can practice cleaning steps there. *Decision: pending; Himal checks what UWGB offers.*

---

## Data-quality issues found (Phase 1)
| No. | Issue | Fix |
|---|---|---|
| 1 | | |
| 2 | | |
| 3 | | |
| 4 | | |
| 5 | | |

---

## Measure checks (Phase 5)
| No. | Measure | Power BI value | Excel / Python value | Match? |
|---|---|---|---|---|
| 1 | Total Sales | | | |
| 2 | On-Time Delivery % | | | |
| 3 | Profit Margin % | | | |

---

## Blockers (three-strike rule)
| No. | Problem | Tries | Fallback chosen | Resolved? |
|---|---|---|---|---|
| 1 | | | | |

---

## Parking Lot (good ideas, NOT for this project)
- 

---

## Interview notes (things I learned and can explain)
- **Why not upload the raw data?** It's ~180k rows (too big for a code repo) and it's someone else's dataset. I link to the source instead and keep it out with `.gitignore`.
- **What is a virtual environment?** A private toolbox of Python packages for one project, so it doesn't break or depend on other projects. 
