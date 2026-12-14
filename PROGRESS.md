# PROGRESS.md — Daily tracker

Update this at the end of every work session (2 minutes). Agents update it too.

**Current phase:** Phase 2 — Excel analysis
**Start date:** 2026-12-12
**Target finish:** Day 10 · **Hard stop:** Day 14

---

## Phase checklist
| No. | Phase | Timebox | Status | Done date |
|---|---|---|---|---|
| 0 | Setup | 1 hr | ☑ Done | 2026-12-14 |
| 1 | Data understanding (Python) | 2 hrs | ☑ Done | 2026-12-12 |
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
| 2 | 2026-12-12 | | **Phase 1 (Claude's part done).** Wrote and ran the profiling notebook, wrote the data dictionary, found 5 data-quality issues, saved a 5,000-row sample. See *Phase 1 notes* below. | Himal: read the notebook, agree/disagree with the 5 issues, make 3 decisions | No |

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
- **Cleaned up extra files.** Deleted the leftover zip and the website click-log file (not part of our project) to free ~120 MB.
- **GitHub repo created** (private for now): https://github.com/himalSubedi0602/supply-chain-dashboard. Checked what got uploaded: only our small text files and the folder sticky notes. No data, no zip, no toolbox folder. Our "do not pack" list worked.
- Small surprise: `openpyxl` wasn't installed, fixed by the toolbox above.
- **Power BI Desktop doesn't run on a Mac.** It's like a game made only for PlayStation: our Mac is a different machine, so it can't run it directly. Options we found: (1) a campus computer or the university's "virtual desktop" (a Windows computer you use through the internet), (2) Power BI in the web browser (works on Mac, but some building tools may be missing), (3) a free "pretend Windows computer" inside the Mac (VMware Fusion + Windows 11 ARM; tight on our 8 GB of memory). Bonus: Excel for Mac has Power Query, so we can practice cleaning steps there. *Decision: pending; Himal checks what UWGB offers.*
  - **Update 2026-12-12:** Logged in to app.powerbi.com with the UWGB email. It worked, with a **Free** license. In simple words: we got a library card, but the basic kind. We can build things in our own private space ("My workspace") but can't share them with others in Power BI. That's fine for us, because we share with screenshots and GitHub. Still to test: can we *build* (make tables, write DAX) in the browser? And still to ask IT about a campus/virtual Windows computer.
  - **Update 2026-12-14:** Confirmed again: Power BI web works, Free license. The "build test" (upload a CSV + make a table with `CALENDAR`) isn't done yet. Must do it before Phase 3. A Free license is enough for the test, since it happens in our own "My workspace."
  - **✅ Build test PASSED (2026-12-14).** The "make a dataset" button didn't work, so we tried a different door: uploaded a tiny Excel file to My workspace. That created a dataset (semantic model). In it, "Open data model" → "New table" → `CALENDAR(...)` made a date table, and "Mark as date table" exists. *Simple version:* the front door was stuck, but the side door opened, and the kitchen inside has the tools we need. **Decision: build in Power BI web. No campus lab needed for the model and DAX.**
  - **Still to check at the start of Phase 3:** (1) edits are still there after closing and reopening; (2) we can build and save report visuals; (3) whether Power Query (cleaning) works in the browser. If (3) doesn't, the backup is: do the cleaning in Power Query inside Excel for Mac, then upload the clean file.

### Phase 1 — Data understanding (2026-12-12)
**What we did, in simple words:**
- **Wrote a "fridge check" notebook** (`python/01_profile_data.ipynb`). It opens the data and checks it step by step: how big it is, what type each column is, what's blank, what's repeated, and whether the columns agree with each other. It runs from top to bottom with no errors.
- **Wrote a data dictionary** (`data/DATA_DICTIONARY.md`). Like labels on every jar: for all 53 columns it says what it means, whether we keep it, and the clean name we'll give it later.
- **Saved a small sample** (`data/sample_5000.csv`). 5,000 rows picked at random for Excel. We used a "fixed seed" (42), which is like shuffling cards the exact same way every time, so we always get the same 5,000 rows. Private columns (names, emails) were removed first.

**Surprises (good to know, explained simply):**
- **Some columns are copies of other columns.** 5 columns are exact twins of other columns (for example "Benefit per order" = "Order Profit Per Order"). Like having two labels for the same jar. We keep one of each.
- **A column name lies.** "Order Profit Per Order" is really profit for *each item*, not each order. If we treated it as per-order, we'd count wrong. We'll rename it "Item Profit."
- **First Class is late 100% of the time.** It promises 1 day but always takes exactly 2. Real life is never that perfect, which tells us this dataset was probably *made up by a computer* (synthetic) for practice. That's OK, but we must say it under "Limitations."
- **Late rate is about the same everywhere** (52%–60% in every region). So the big difference is the *shipping mode*, not the place. This is just a hint for later, not a finding yet.
- **Same category, two departments.** "Electronics" shows up under both Footwear and Outdoors. And the United States is split into 4 regions. This matters in Phase 4 when we build the lookup tables.

**Challenges:** None blocking. One small mix-up: the plan's late-rate formula (Phase 5) counts canceled orders in the bottom of the fraction. That makes the late rate look lower (54.8% instead of 57.3%). We'll fix the formula in Phase 5 (see issue 2).

**Decisions (Himal agreed with all 3 suggestions on 2026-12-12):**
1. ✅ Canceled shipments are **left out** of on-time / late rates.
2. ✅ Trends show **Jan 2015 – Sep 2017** only, with a note on the dashboard.
3. ✅ Profit margin = profit ÷ **Net Sales** (after discount), because that's the money actually received.

**Fix after feedback:** Himal found the data dictionary hard to read (one big table with 6 columns squeezed together). Rewrote it as small, narrow tables: first the 31 columns we keep, then the 22 we drop, grouped by *why*. Like sorting a messy drawer into labeled trays.

---

## Data-quality issues found (Phase 1)
| No. | Issue | Simple version | Fix (Phase 3, Power Query) |
|---|---|---|---|
| 1 | Order and shipping dates are stored as text | The computer sees "1/31/2018" as words, not a date, so it can't group by month | Change type to Date/Time; add Order Date, Month, Year |
| 2 | 7,754 canceled shipments (CANCELED or SUSPECTED_FRAUD) aren't deliveries, but 4,423 of them look "late" by their days | Counting a package that never left as "late" is unfair | `Is Late` comes from Delivery Status only; leave canceled rows out of the late-rate count |
| 3 | Data changes shape from Oct 2017: 1 item per order, only 8–20 products (normally ~40–50), sales falling | Like a diary where the last pages are half torn out: it would look like business crashed | Show trends Jan 2015 – Sep 2017, or clearly mark the last 4 months |
| 4 | Country names are in Spanish (Estados Unidos, Francia, México; customer country "EE. UU.") | The map doesn't understand "Francia" | Replace with English names |
| 5 | Confusing / duplicate columns: profit column is per item, not per order; 5 columns are exact copies; "Sales" is before discount | Two labels for one jar, and one label is wrong | Drop the copies; rename to Item Profit, Gross Sales, Net Sales |

Also small: 4 columns are empty or always the same value (dropped); "South of  USA" has a double space (trim); 3 rows have customer address values shifted (column not used, so no fix).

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
| 1 | Power BI web (Free license): clicking "Create only semantic model" creates nothing. No pop-up, no error, My workspace stays empty. *Simple version:* we pressed the "make" button and nothing came out of the machine, and it didn't say why. | 2 (2026-12-14) | Stop retrying. Ask UWGB IT (campus lab / virtual desktop / why creating fails). Not needed until Phase 3, so we continue with Phase 2. **Resolved:** uploading an Excel file (My workspace → Upload) worked instead, and the build test passed. | ☑ Yes (2026-12-14) |

---

## Parking Lot (good ideas, NOT for this project)
- 

---

## Interview notes (things I learned and can explain)
- **Why not upload the raw data?** It's ~180k rows (too big for a code repo) and it's someone else's dataset. I link to the source instead and keep it out with `.gitignore`.
- **What is data profiling?** Checking the data before analyzing it: size, types, blanks, duplicates, and whether columns agree. My best example: the "Order Profit Per Order" column is actually profit per *item*. I proved it because the value differs between items of the same order in 70% of orders.
- **Data-quality fix to explain in the interview (pick one):** canceled shipments. 7,754 rows were never delivered, but 4,423 of them look late by their dates. I left them out of the late rate, so the rate is 57.3% instead of a misleading 54.8%. (Same result whether you count item rows or whole orders: 2,855 of 65,752 orders were canceled.)
- **How I got Power BI working on a Mac:** Power BI Desktop is Windows-only, so I used Power BI on the web with my university account (Free license). Creating a dataset from the "paste data" button failed silently, so I uploaded an Excel file instead and tested that I could write DAX and mark a date table in the browser.
- **What is a virtual environment?** A private toolbox of Python packages for one project, so it doesn't break or depend on other projects. 
