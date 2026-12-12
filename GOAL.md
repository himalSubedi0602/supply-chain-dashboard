# GOAL.md — What "done" looks like (read this when you feel stuck)

## The one-sentence goal
Build a **Supply Chain Performance Dashboard** that answers *why deliveries are late and where profit is lost*, using Excel, Power Query, Power BI (DAX + data model), Python, Word, and PowerPoint — finished in **~2 weeks** and ready to show recruiters (Menasha Data Analyst Intern, Summer 2027).

## Why this project exists
- Close the skill gap in the Menasha posting: **Power BI, Power Query, data relationships, DAX, intermediate Excel, generative AI tools, capstone presentation.**
- Give me a real project I can **explain line by line** in an interview.

## Business questions (the ONLY questions this project answers)
1. Why are deliveries late, and where (region, shipping mode, market) is it worst?
2. Which products, categories, regions, and customer segments make or lose money?
3. How are sales, profit, and on-time delivery changing over time?
4. What 3–5 actions would improve on-time delivery and profit?

## Definition of Done (all must be true)
- [ ] Clean data loaded into Power BI through Power Query (steps documented)
- [ ] Star-schema model: 1 fact table + 5 dimension tables (incl. a Date table)
- [ ] At least 10 DAX measures, each with a comment explaining it
- [ ] 3 dashboard pages: Executive Overview, Delivery Performance, Product & Profit
- [ ] Excel workbook with PivotTables, XLOOKUP, conditional formatting, 2 charts
- [ ] 3–5 written findings, each with a number and a recommendation
- [ ] 1-page Word report + 5–6 slide PowerPoint deck
- [ ] GitHub repo with README, screenshots, and folder structure from PLAN.md
- [ ] I can explain: star schema, filter context, 3 DAX measures, 1 data-quality fix, how I checked AI output

## Scope
**In scope:** the DataCo dataset only, the 4 business questions, the tools listed above.

**Out of scope (do NOT start these during this project):**
- Machine learning / forecasting models
- Live data, APIs, databases, cloud deployment, web apps
- More than 3 dashboard pages
- Pixel-perfect design tweaks beyond one consistent theme
- A second dataset
- Paid tools of any kind (budget is $0 beyond my Claude and ChatGPT subscriptions)

Ideas that come up go into the **Parking Lot** in PROGRESS.md, not into the project.

## Anti-loop rules (how I avoid getting stuck)
1. **Timebox every phase.** Each phase in PLAN.md has a time limit. When time is up, ship the "good enough" version and move on.
2. **Three-strike rule.** If the same error or problem fails 3 times:
   - Stop retrying the same fix.
   - Write the problem in PROGRESS.md → "Blockers".
   - Try ONE simpler alternative (listed in PLAN.md "Fallbacks"), or skip and come back later.
3. **30-minute rule.** Stuck on one thing for 30 minutes → ask AI to *explain the concept*, not to "fix it again."
4. **No redesign after Phase 4.** Once the data model is built, don't restructure it unless a measure is mathematically wrong.
5. **Good enough beats perfect.** A finished 3-page dashboard is worth more than a perfect half-finished one.
6. **One phase at a time.** Don't start the dashboard before the model works. Don't start slides before the findings are written.
7. **Check numbers once, not forever.** Verify each key number against one other source (Excel pivot or Python). If they match, move on.
8. **Daily check-in (2 min):** update PROGRESS.md — what I did, what's next, any blocker.

## "Good enough" for each deliverable
| No. | Deliverable | Good enough means |
|---|---|---|
| 1 | Excel workbook | Works, has the 4 required features, one Findings tab |
| 2 | Power Query | Correct types, no junk columns, added columns work |
| 3 | Data model | Relationships connect and slicers filter every visual |
| 4 | DAX | 10 measures return correct numbers (spot-checked) |
| 5 | Dashboard | 3 pages, readable titles, one color theme, slicers work |
| 6 | Findings | 3–5 findings with numbers that match the dashboard |
| 7 | Report + deck | Clear, short, no typos |
| 8 | GitHub | README explains it in 2 minutes of reading |

## Deadline
- Target: **10 working days** (~2–3 hrs/day).
- Hard stop: **14 days.** Whatever is done by then gets polished and published.
