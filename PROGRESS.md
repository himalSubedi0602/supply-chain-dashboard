# PROGRESS.md — Daily tracker

Update this at the end of every work session (2 minutes). Agents update it too.

**Current phase:** Phase 9 — Publish
**Start date:** 2026-12-12
**Target finish:** Day 10 · **Hard stop:** Day 14

---

## Phase checklist
| No. | Phase | Timebox | Status | Done date |
|---|---|---|---|---|
| 0 | Setup | 1 hr | ☑ Done | 2026-12-14 |
| 1 | Data understanding (Python) | 2 hrs | ☑ Done | 2026-12-12 |
| 2 | Excel analysis | 4 hrs | ☑ Done | 2026-12-14 |
| 3 | Power Query cleaning | 4 hrs | ☑ Done | 2026-12-14 |
| 4 | Data model | 3 hrs | ☑ Done | 2026-12-14 |
| 5 | DAX measures | 5 hrs | ☑ Done | 2026-12-15 |
| 6 | Dashboard | 5 hrs | ☑ Done | 2026-12-15 |
| 7 | Insights | 2 hrs | ☑ Done | 2026-12-16 |
| 8 | Word report + PowerPoint | 4 hrs | ☑ Done | 2026-12-16 |
| 9 | Publish | 1 hr | ◐ Doing | |

Status options: ☐ To Do · ◐ Doing · ☑ Done · ⚠ Blocked

---

## Daily log
| No. | Date | Hours | What I did | Next step | Blocker? |
|---|---|---|---|---|---|
| 1 | 2026-12-12 | | **Phase 0 started (Claude's part done).** Made the project folders, a private Python "toolbox", a data README, and made the .gitignore stricter. See *Phase 0 notes* below. | Himal: download the data, create GitHub repo, check Power BI | No |
| 2 | 2026-12-12 | | **Phase 1 (Claude's part done).** Wrote and ran the profiling notebook, wrote the data dictionary, found 5 data-quality issues, saved a 5,000-row sample. See *Phase 1 notes* below. | Himal: read the notebook, agree/disagree with the 5 issues, make 3 decisions | No |
| 3 | 2026-12-14 | | Power BI build test passed (Phase 0 done). **Phase 2 started:** Claude built the Excel workbook skeleton. | Himal: open workbook, check formulas, build 3 PivotTables + 2 charts + Findings | No |
| 4 | 2026-12-14 | | **Phase 2 done.** Himal built 4 pivots, 2 charts and 3 findings in Excel; all numbers match Python. Found the extra-spaces problem along the way. | Phase 3: Power Query cleaning in Power BI web | No |
| 5 | 2026-12-14 | | **Phase 3 done.** Dataflows in Power BI web need paid capacity, so cleaning moved to Excel for Mac. Fixed encoding and the "gateway" error. Clean table FactOrders (180,519 × 35) loaded into `data/supply_chain_model.xlsx`; all 12 checks match Python. | Phase 4: build the star schema (dimension tables + relationships) | No |
| 6 | 2026-12-14 | | **Phase 4 done.** Built the star schema: 5 tables in Excel Power Query, uploaded to Power BI web, DimDate made with DAX, 5 relationships. Slicer test matches Python. Found data issue #6 (markets take turns). | Phase 5: DAX measures | No |
| 7 | 2026-12-15 | | **Phase 5 done.** Built 16 DAX measures in Power BI web (money, delivery, time, targets and ranking). All match Python. | Phase 6: build the 3-page dashboard | No |
| 8 | 2026-12-15 | | **Phase 6 done.** Built the 3-page dashboard in Power BI web and added one measure (17 now). Numbers match Python. Final screenshots saved. | Phase 7: write 3–5 findings with recommendations | No |
| 9 | 2026-12-16 | | **Phase 7 done.** 4 findings, each with a number and a recommendation, in `report/FINDINGS.md`. Checked the dataset license (CC BY 4.0) and added credit. **Phase 8 started:** Claude drafted the report and slides. **Phase 8 done:** Himal checked and approved both, and both have PDF copies. | Phase 9: finish the README, retake `overview.png`, privacy check, go public | No |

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

### Phase 2 — Excel analysis (started 2026-12-14)
**What Claude built, in simple words:** `excel/supply_chain_analysis.xlsx`, made by the script `python/02_build_excel.py` (so it can be rebuilt the same way any time).
- **Data sheet:** the 5,000 sample rows as an Excel Table. Gray headers = data as it came. **Green headers = columns Excel calculates with formulas**, like a calculator built into the sheet:
  - *Is Late* = 1 if the status says "Late delivery", else 0. Averaging 1s and 0s gives the late rate (e.g., 1,1,0,0 → average 0.5 = 50% late).
  - *Shipping Delay Days* = real days − scheduled days.
  - *Order Month*, *Order Year*, *In Trend Window* (Yes up to Sep 2017), *Is Canceled*.
  - *Target On-Time %* uses **XLOOKUP**: like looking up a friend's phone number in a contact list. It takes the row's region, finds it in the Targets sheet, and brings back the target.
- **Targets sheet:** the contact list for XLOOKUP: 23 regions, each with the 90% target from PLAN.md.
- **Colors (conditional formatting):** late deliveries turn red, money-losing items turn orange. Like a teacher's red pen that marks mistakes automatically.
- **Findings sheet:** empty, for Himal's 3 observations.

**Small fix along the way:** the region "South of  USA" has a double space, so XLOOKUP wouldn't find "South of USA" in the list. We wrapped it in `TRIM()`, which squeezes extra spaces out. Like fixing a typo before searching a contact list.

**Check (2026-12-14):** Himal opened the workbook in Excel for Mac. All formulas calculate, XLOOKUP shows 90% (no `#NAME?` error), and the red/orange colors appear. ✅

**Pivot 1 (late rate by Shipping Mode) ✅ matches Python exactly:** First Class 100.0%, Same Day 47.8%, Second Class 79.1%, Standard Class 41.5%, total 58.7% (sample, canceled left out).
- **Challenge on the way:** (1) The pivot first only grabbed column A (`Data!$A:$A`) because a whole column was selected. Fix: type the table name `OrdersSample`, so it always takes the whole table. (2) The first numbers were a bit low (First Class 94.8%, total 56.2%) because the "Is Canceled" filter was still on "All". *Simple version:* we were counting packages that never left the warehouse as "not late," which made delivery look better than it is. Setting the filter to "No" fixed it.

**Pivot 2 (late rate by Region) ✅ matches Python** (23 regions, total 58.7%). Range: North Africa 46.4% (lowest) to Southern Africa 66.7% (highest).
- **Himal's pivot revealed a hidden problem:** some names have invisible spaces at the end ("US Center ", "West of USA "). *Simple version:* "Toys" and "Toys " look the same to us but are different words to a computer, like two keys that look alike but only one opens the door. Checked the full data: this happens in 3 regions, 5 categories, 1 department and 4 product names. Fix in Phase 3: Power Query **Trim** on all text columns. Data dictionary and notebook updated.
- **Watch out:** some regions have very few rows in the sample (Central Asia 16, Canada 29, Southern Africa 33), so their percentages can swing by chance.

**Pivot 3 (sales & profit by Category) ✅ matches Python to the cent:** total profit $120,915.19 on net sales $925,155.55 (margin 13.1%). Top: Fishing $23,805, Cleats $14,663, Camping & Hiking $11,192. Bottom: Golf Shoes $0.42, Pet Supplies −$21, Hunting & Shooting −$59.
- *Simple version of what it shows:* a few categories bring in most of the money. The top 8 of 50 categories make 80.5% of the profit. That's the "80/20 rule" (Pareto): like how a few players score most of a team's points.

**Chart 1 (late rate by Shipping Mode, column chart) ✅** Title "First Class is late on every order", legend removed, axis capped at 100%.
- **Challenge:** on Mac, Excel's chart buttons are small icons with no names, so "Column chart" was hard to find. Fix: hover over the icons in the Insert tab, or use Insert → Recommended Charts.
- *Simple version of why we changed the title:* a chart title should say the answer, not just the topic, like a newspaper headline ("Team wins 3–0") instead of a label ("Football").

**Chart 2 (monthly net sales line, Jan 2015 – Sep 2017) ✅** 33 months, matches Python (Jan 2015 $28,369; lowest Mar 2016 $22,195; highest Sep 2017 $30,542; average ~$26,100 a month in the sample).
- *Simple version of what it shows:* sales go up and down a little each month but stay in the same band, like a heartbeat line. No big growth, no big drop. 2015 and 2016 had almost the same sales ($313k vs $312k in the sample).

**Findings tab ✅** 3 findings, each = what I saw + a number + so what: (1) First Class late 100% vs Standard 41.5%; (2) shipping mode matters more than region (modes 41–100% late, regions 46–67%); (3) top 8 of 50 categories make ~80% of profit, Pet Supplies and Hunting & Shooting lose money.
- **Challenge:** at first it wasn't clear what a "finding" is. *Simple version:* a finding is what you'd tell a friend about your chart in one or two sentences: what you saw, the number that proves it, and why it matters.
- **Safety fix:** the Excel file is now hand-built work, so the build script (`02_build_excel.py`) now refuses to run if the file already exists. Otherwise it could erase the pivots and charts. Also: remember to **save (Cmd + S)**. Excel doesn't save by itself for local files.

**Phase 2 done.** All 4 pivots and both charts were checked against Python and match.

### Phase 3 — Power Query cleaning (started 2026-12-14)
**First question: where can Power Query run?** Himal chose to try Power BI web first, with Excel for Mac as the backup.
- **Try 1, Dataflow Gen2 ❌:** error "not supported in the SharedOnPremium SKU. Assign a supported SKU capacity." *Simple version:* Dataflow Gen2 needs a paid "engine room" (Fabric capacity) behind the workspace. Our free My workspace doesn't have one, like trying to run a dishwasher in a house with no water pipes.
- **Try 2, Dataflow Gen1 ❌:** not offered in the New item list at all.
- **Try 3, Power Query inside a semantic model:** skipped. *(Correction 2026-12-15: the web model editor does show a "Transform data" button, so this might have worked. We never tested it.)* The Upload button had moved, and even if it worked, our 96 MB CSV would need OneDrive first. Too much risk for a 4-hour phase.
- **✅ Decision (2026-12-14): clean the data with Power Query in Excel for Mac.** Then upload the clean file to Power BI web for the model, DAX and dashboard (Phases 4–6). *Simple version:* the web kitchen had no stove, so we cook at home (Excel) and bring the finished dish to the party (Power BI). It's the same Power Query and the same recipe language (M), so the skill is identical.
- **Power Query works in Excel for Mac ✅.** Data → Get Data → Text/CSV opened the Power Query Editor.
- **Claude wrote the cleaning recipe** (`powerbi/power_query/FactOrders.pq`, 11 steps) and a Spanish → English list of all 164 countries (`data/country_names.csv`).
- **Challenge 1, letters would break:** the recipe Excel made by itself didn't say how the file's letters are stored, so "México" would have become "M�xico". *Simple version:* like reading a letter written in a different alphabet. We told Power Query which alphabet to use (Encoding 1252 = latin-1).
- **Challenge 2, "An on-premises data gateway is required to connect":** Excel for Mac can only open a file if its full address is written out in one piece, and only one file per recipe. Our first recipe glued the address together from two parts and also opened a second file (the country list). *Simple version:* the guard only lets in visitors whose full name is on the list. Fix: wrote the full path, and typed the country list right into the recipe. ✅ No errors after that.
- **Loaded and checked ✅.** Named the query `FactOrders`, loaded 180,519 rows into `data/supply_chain_model.xlsx` (34 MB, kept off GitHub). Claude opened the saved file and checked it against Python: same row count, same totals to the cent (Net Sales $33,054,402.38, Item Profit $3,966,902.97), 98,977 late, 7,754 canceled, no duplicates, no blanks, all 164 countries in English, no extra spaces left. *Simple version:* we weighed the groceries before and after washing them, and nothing fell out of the bag.
- **Documented** every step in `powerbi/POWER_QUERY_STEPS.md`.
- Small note: the workbook also has an empty "Sheet1". Harmless, can be deleted.

**Phase 3 done.**

### Phase 4 — Data model / star schema (started 2026-12-14)
**The idea in simple words:** our one giant table repeats the same details thousands of times ("Fishing, Fan Shop" on every fishing row). We split it into **one main table + small lookup tables**, connected by ID numbers. Like a school attendance book that only writes the student number, plus a separate student list that says who number 42 is. Drawn out, it looks like a star: the main table in the middle, the lookup tables around it.
- **FactOrders** (middle of the star): what happened. IDs, dates, money, days, late or not. 180,519 rows, 23 columns.
- **DimProduct** (118 rows): product → category → department.
- **DimCustomer** (20,652 rows): customer → segment.
- **DimGeography** (167 rows): country → region → market. Its ID is "Country | Region" (e.g., "United States | West of USA"), because the US appears in 4 regions, so a country name alone isn't a unique ID.
- **DimShipping** (4 rows): mode, promised days, and a sort order (fastest → slowest).
- **DimDate** (calendar): made later in Power BI with DAX.
- **How it's built:** the Phase 3 query is renamed **CleanOrders** and becomes the "prep table" (not loaded). The 5 new queries all start from it. Recipes are in `powerbi/power_query/`. Claude checked the expected row counts in Python first: every ID appears exactly once in its lookup table.
- **Part 1 done in Excel ✅ (2026-12-14).** Himal renamed the old query to CleanOrders, built the 5 new queries with "Reference" + pasted recipes, loaded them, deleted the old 35-column sheet and the empty Sheet1, and saved. Claude checked the saved file: all row counts match, every ID is unique in its lookup table, every row in FactOrders finds its match in every lookup table, and totals are unchanged. The file shrank from 34 MB to 23 MB. *Simple version:* writing "Fishing, Fan Shop" once in a list instead of thousands of times saves a lot of paper.
- **Small hiccups:** (1) the new sheet was called "FactOrders (2)" because the old sheet still had the name. Fixed by deleting the old sheet first, then renaming. (2) The first check showed the old file, because Excel hadn't saved yet. Lesson: always Cmd + S before checking.
- **Part 2A done in Power BI web ✅.** Uploaded the workbook to My workspace. Power BI connected 4 lookup tables to FactOrders **by itself**, because the ID columns have the same names (Customer Id, Product Id, Geo Key, Shipping Mode). All 4 are correct: many-to-one, active, one-direction filtering. *Simple version:* "many-to-one" means one product in the list matches many sales rows, like one student matching many days in the attendance book. "One direction" means picking a product filters the sales, not the other way round.
- **Part 2B–2D done ✅ (with help from a second Claude chat).** Made **DimDate** with DAX (it hung once; a page refresh fixed it), marked it as the date table, and connected FactOrders[Order Date] → DimDate[Date]. Test report: Sum of Net Sales card + Market slicer + Year slicer. Every value matches Python: total 33.05M, Europe 9.77M, 2015/16/17/18 = 11.09M / 11.06M / 10.61M / 0.30M. **Slicers filter correctly, so Phase 4 is done.** The report also saved fine on the Free license.
- **Limit found:** "Sort by column" isn't available in the browser, so month names would sort A→Z. Workaround: use "Year Month" (2016-03), which sorts correctly.
- **🔍 BIG discovery (data-quality issue #6): the markets take turns.** The helper noticed Europe 2016 was only $684K vs $9.77M total. Checking month by month: in **26 of 37 months only ONE market has any orders**. LATAM sells Jan–May 2015, then Europe Jun–Oct 2015, then Pacific Asia Oct 2015–Mar 2016, then USCA Apr–Jul 2016, then 4 markets at once Aug–Dec 2016 (all except LATAM), all 5 only in Jan 2017, then mostly one at a time again (LATAM, Europe, Pacific Asia). Africa only appears Aug 2016–Jan 2017. *Simple version:* it's like a school where only one class comes to school each month. You can't say "Class A got better this year" if Class A was only there in March. This confirms the data is computer-generated. **What it means for us:** (1) **don't** compare markets or regions over time (no "Europe grew X%" claims); (2) totals over time are OK; (3) late rates and profit by market/region/mode are still fine because they don't depend on time; (4) say it under Limitations. Full write-up: `powerbi/DATA_MODEL.md`.

**Phase 4 done.**

### Phase 5 — DAX measures (started 2026-12-15)
**In simple words:** a measure is a saved formula that answers one question, like "what % of orders came on time?" You write it once and it recalculates for whatever you click, like a scoreboard that changes when you pick a different team. *Technical term: filter context.* Full explanation and the list of measures: `powerbi/DAX_MEASURES.md`.
- Himal types the measures in Power BI web. Claude works out each right answer in Python first, then compares.
- **Group 1, Money ✅ (2026-12-15):** Total Sales ($33.05M), Total Profit ($3.97M) and Profit Margin % (12.0%) all match Python. *Simple version:* for every $100 sold, the company keeps about $12.
- **Challenge:** the 12% was nowhere to be seen. We were in **Model view**, which shows the recipes but never the cooked food. Fix: **DAX query view** (bottom of the screen) runs a measure and shows its result. It shows 0.12, which is the same as 12%.
- **Group 2, Delivery ✅ (2026-12-15):** Total Orders 65,752, Delivered 62,897, Late 36,048, Late Rate 57.3%, On-Time 42.7%, average delay 0.565 days. All 6 match Python. *Simple version:* out of every 10 packages that weren't canceled, almost 6 came late. New word learned: `CALCULATE` = "do this sum, but only for these rows", like counting only the red marbles in the jar.
- **Group 3, Time ✅ (2026-12-15):** Sales last month, change vs last month, sales last year, change vs last year. Checked Jan 2016 and Sep 2017: both match Python to the cent. *Simple version:* the calendar table lets the computer flip back one page (last month) or one whole calendar (last year) and compare. Example: Sep 2017 sales were 3.1% above August and 14.1% above Sep 2016.
- **Group 4, Targets and ranking ✅ (2026-12-15):** on-time delivery is 47.3 percentage points below the 90% goal. All 118 products ranked by profit: the top product is a gun safe ($756k) and the top 8 products make about 85% of all profit. Only 3 products lose money, about $1,391 together. *Simple version:* a few star players score almost all the goals, and the 3 weakest players barely hurt the team.
- **All 16 measures are built and match Python.** Himal found filter context hard to explain at first. The classroom example helped (same question, different people in the room), and the quick check was answered correctly.

**Phase 5 done.**

### Phase 6 — Dashboard (started 2026-12-15)
**In simple words:** until now we prepared the ingredients. Now we put them on 3 plates (pages): how the business is doing, why deliveries are late, and what makes or loses money. Himal builds every visual in Power BI web; Claude works out the right numbers in Python to compare.
- **Page 1 answers to compare (Python, no filters):** sales $33.05M, profit $3.97M, margin 12.0%, on-time 42.7%, average delay 0.57 days.
- **Page 1 built and checked (2026-12-15).** Himal built it with help from a browser assistant. All 5 cards match Python, both with no filters and with 2016 selected. The map and the 3 slicers work. Full list of visuals and numbers: `powerbi/DASHBOARD.md`.
- **Page 1 tidied (2026-12-15).** Himal lined up the cards, slicers and charts. All 33 months now show without scrolling, the last card's label is no longer cut off, and the note about Sep 2017 is at the bottom. Small touch-ups left for the final polish: a bigger page title, and a map title that fits on one line.
- **Page 2 built and checked (2026-12-15).** It shows why orders are late. Every number visible in the screenshot matches Python: the gap (−47.3%), the late rates by shipping mode, and the region totals. Key influencers says First Class is 2.03 times and Second Class 1.52 times as likely to be late (Python: about 2.0 and 1.5). *In simple words: how you ship matters a lot, where you ship matters a little.*
- **Page 2 touch-ups left:** make "late" red, show the missing Standard Class labels, and leave First Class selected in Key influencers.
- **Screenshots saved along the way** in `powerbi/screenshots/progress/`, from the first Excel charts to the finished pages. They show how the project grew.
- **Page 2 touched up (2026-12-15).** Late is now red, the Standard Class labels show (40.2% early, 39.8% late, 20.0% on time), and Key influencers explains First Class.
- **Page 3 built and checked (2026-12-15).** It shows where the profit comes from. Himal added one new measure, Cumulative Profit % (17 measures now). The reported values match Python for all years, and the screenshot matches Python for 2016.
- **Suggested: no drill-through page.** PLAN.md lists one under polish, but GOAL.md says no more than 3 pages. The Decomposition Tree already lets people dig into one region.
- **Idea for Phase 7 findings:** 18.7% of item rows lose money, $3.88M in total, even though only 3 products lose money overall. *Like a lemonade stand that loses money on 1 in 5 cups but still earns overall.*
- **Finished (2026-12-15).** All 3 pages have a note saying the titles describe all years and markets together, and products that lose money are red. Final pictures: `overview.png`, `delivery.png` and `product_profit.png` in `powerbi/screenshots/`.
- **Backup file:** the download worked (2026-12-16). It's a 5.5 MB `.pbix` file in `powerbi/`. It holds a copy of the cleaned data inside, so we checked the license first (2026-12-16). The original page says CC BY 4.0: you may share the data if you credit the authors and say what you changed. *Like borrowing a friend's recipe: fine to share, but say whose it is.* The Kaggle copy says CC0 (no credit needed), but we follow the original. Credit is in `data/README.md`. **Himal's decision (2026-12-16):** keep the file off GitHub for now and add it later. It's on the "do not pack" list (`.gitignore`), so it can't slip in by accident. **Before adding it:** check that the Power BI file shows no personal details, such as an email in its data source.

**Challenges:**
- **The building tools were missing.** A new report showed only the Filters pane and an empty page. *Like opening a toolbox and finding only one drawer.* The browser assistant got the Visualizations and Data panes showing, and building could start.
- **A filter went in the wrong box.** The "stop at Sep 2017" filter was meant only for the line chart, but it landed in "Filters on all pages". The cards dropped to $30.77M sales and $3.69M profit. *Like putting a "no sugar" sign on the whole kitchen when you meant one cup.* Moving it to "Filters on this visual" brought back $33.05M and $3.97M. We caught it because we had the right answers written down first.
- **Titles don't change when you use a slicer.** With 2016 selected, the title still says "Only 3 products lose money overall", but no product lost money in 2016. *Like a sign saying "It's raining" that stays up when the sun comes out.* Fix: a small note on each page saying the titles describe all years together.
- **The Year slicer stayed a slider.** The browser assistant couldn't change it to a list. It still works: drag both ends to 2016 to see only 2016.


### Phase 7 — Insights (started 2026-12-16)
**In simple words:** the dashboard shows the numbers. Now we say what they mean and what to do about them, like a doctor who reads the test results and then gives advice. The draft is in `report/FINDINGS.md`.
- **Himal's ideas:** promise First Class in 2 days instead of 1; protect the 8 best products and review the weakest ones; look at the products that lose money.
- **We tested the ideas against the data.** The first two hold up. With a 2-day promise and the same delivery times, on-time delivery would go from 42.7% to 58.0%.

**Challenge:**
- **"Cut the products that lose the most" would backfire.** The 8 products with the biggest losses are also the 8 that earn the most, because they sell the most. Every one of them loses money on about 19% of sales. *Like closing a lemonade stand's busiest table because it spills the most cups: it also sells the most cups.* Better idea: look at the 6,301 worst sales first, because they make up 53% of all losses.

### Phase 8 — Word report + PowerPoint (started 2026-12-16)
**In simple words:** now we tell the story to other people. The report is a one-page letter, and the slides are for talking out loud.
- **Claude made the drafts** with `python/03_build_report_and_deck.py`: `report/findings_report.docx` and `presentation/capstone_deck.pptx` (6 slides with speaker notes). The script won't overwrite them, so Himal's edits are safe.
- **Himal's part:** open both, change the wording to sound natural, practice, and export both as PDF.

**Challenge:**
- **The slides wouldn't open on the Mac.** The Python tool that made them left one line out of the file's "table of contents", the line that says where the speaker notes are. *Like a book with a chapter missing from its contents page: some readers shrug, but Apple's apps got stuck.* We tested simpler versions until we found the cause, then added the missing line. We also changed the font from Calibri to Arial, which Macs and Windows both have. Keynote now opens the slides.
- **Word wouldn't save a PDF from a script.** The save command failed each time, so we made the PDF with Pages (Apple's version of Word) instead. *Like a stuck door: we used the other door.* Word confirmed the report is one page.

### Phase 9 — Publish (started 2026-12-16)
**In simple words:** we clean the house before inviting guests. Strangers should understand the project in 2 minutes, and nothing private should be lying around.
- **README finished:** main finding first, then all 3 dashboard pictures, the findings, how it was built, how AI helped, and the limits.
- **Fixed a wrong phrase:** the old README said "180,000+ orders". There are 180,519 *item rows* but only 65,752 orders. *Like counting every item on your receipts instead of counting the receipts.*
- **Privacy check before going public.** Searched every file and every old commit: no passwords, keys, phone numbers or raw data file. *Like checking your pockets before lending someone your coat.*
- **Himal's decision:** make this one repo public, so people can see the whole project. The Power BI file stays off for now.

---

## Data-quality issues found (Phase 1)
| No. | Issue | Simple version | Fix (Phase 3, Power Query) |
|---|---|---|---|
| 1 | Order and shipping dates are stored as text | The computer sees "1/31/2018" as words, not a date, so it can't group by month | Change type to Date/Time; add Order Date, Month, Year |
| 2 | 7,754 canceled shipments (CANCELED or SUSPECTED_FRAUD) aren't deliveries, but 4,423 of them look "late" by their days | Counting a package that never left as "late" is unfair | `Is Late` comes from Delivery Status only; leave canceled rows out of the late-rate count |
| 3 | Data changes shape from Oct 2017: 1 item per order, only 8–20 products (normally ~40–50), sales falling | Like a diary where the last pages are half torn out: it would look like business crashed | Show trends Jan 2015 – Sep 2017, or clearly mark the last 4 months |
| 4 | Country names are in Spanish (Estados Unidos, Francia, México; customer country "EE. UU.") | The map doesn't understand "Francia" | Replace with English names |
| 5 | Confusing / duplicate columns: profit column is per item, not per order; 5 columns are exact copies; "Sales" is before discount | Two labels for one jar, and one label is wrong | Drop the copies; rename to Item Profit, Gross Sales, Net Sales |

| 6 | **Markets take turns over time:** in 26 of 37 months only one market has orders (found in Phase 4) | Like a school where only one class attends each month | No fix possible (it's how the data was generated). Don't compare markets/regions across time; mention under Limitations |

Also small: 4 columns are empty or always the same value (dropped); **extra spaces in text** in Region, Category, Department and Product names (found in Phase 2, see below; trim); 3 rows have customer address values shifted (column not used, so no fix).

---

## Measure checks (Phase 5)
| No. | Measure | Power BI value | Excel / Python value | Match? |
|---|---|---|---|---|
| 1 | Total Sales | 33,054,402 | 33,054,402.38 | ✅ (rounding) |
| 2 | On-Time Delivery % | 0.427 | 42.69% | ✅ (rounding) |
| 3 | Profit Margin % | 0.12 | 12.0% | ✅ |

---

## Blockers (three-strike rule)
| No. | Problem | Tries | Fallback chosen | Resolved? |
|---|---|---|---|---|
| 1 | Power BI web (Free license): clicking "Create only semantic model" creates nothing. No pop-up, no error, My workspace stays empty. *Simple version:* we pressed the "make" button and nothing came out of the machine, and it didn't say why. | 2 (2026-12-14) | Stop retrying. Ask UWGB IT (campus lab / virtual desktop / why creating fails). Not needed until Phase 3, so we continue with Phase 2. **Resolved:** uploading an Excel file (My workspace → Upload) worked instead, and the build test passed. | ☑ Yes (2026-12-14) |

---

## Parking Lot (good ideas, NOT for this project)
- **After the project is finished:** make a Claude artifact (a shareable page) that explains the whole project with screenshots. Material: this file, `powerbi/DASHBOARD.md` and `powerbi/screenshots/`.
