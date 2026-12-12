# PLAN.md — Supply Chain Performance Analysis

Full build plan: goal, data, tech stack, methodologies, phases, timeline, and fallbacks.
Read **GOAL.md** first. Track progress in **PROGRESS.md**. Agent rules are in **AGENTS.md**.

---

## 1. Project summary
| Item | Detail |
|---|---|
| Scenario | Data analyst at a packaging / supply chain company |
| Main question | Why are deliveries late, and where is profit lost? |
| Target role | Menasha Corporation — Data Analyst Intern (Summer 2027) |
| Time | ~22–30 hrs manual, ~12–18 hrs with Claude Code / Codex |
| Budget | $0 (free tools + existing Claude and ChatGPT subscriptions) |
| Machine | Mac (M3, 8 GB RAM) + Windows campus lab or Power BI web for Power BI |

---

## 2. Data

**Dataset:** DataCo Smart Supply Chain for Big Data Analysis
- **Where:** Kaggle (search "DataCo Smart Supply Chain") or Mendeley Data. Free account needed for Kaggle.
- **Main file:** `DataCoSupplyChainDataset.csv` (~180,000 rows, ~2015–2018)
- **Encoding:** open with `latin-1` if characters look broken.
- **Do not commit the raw CSV to GitHub** — link to the source instead.

**Key columns (verify exact names in Phase 1):**
| No. | Group | Columns |
|---|---|---|
| 1 | IDs | Order Id, Order Item Id, Customer Id, Product Card Id |
| 2 | Dates | order date (DateOrders), shipping date (DateOrders) |
| 3 | Delivery | Days for shipping (real), Days for shipment (scheduled), Delivery Status, Late_delivery_risk, Shipping Mode |
| 4 | Money | Sales, Order Item Total, Order Profit Per Order, Benefit per order, Order Item Discount Rate |
| 5 | Product | Category Name, Department Name, Product Name, Order Item Quantity |
| 6 | Customer | Customer Segment |
| 7 | Geography | Market, Order Region, Order Country, Order City |

**Columns to drop:** Customer Email, Customer Password, Customer Fname/Lname, Customer Street, Product Image, Product Description (empty), Order Zipcode (mostly blank).

---

## 3. Tech stack
| No. | Tool | Purpose | New to me? |
|---|---|---|---|
| 1 | Python 3 + pandas | Data profiling, quality checks, sample export | No |
| 2 | Jupyter / VS Code | Running Python notebooks | No |
| 3 | Microsoft Excel | PivotTables, XLOOKUP, conditional formatting, charts | Partly |
| 4 | Power Query (M) | Cleaning and shaping data in Power BI | **Yes** |
| 5 | Power BI Desktop / Service | Data model, DAX, dashboard | **Yes** |
| 6 | DAX | Measures and KPIs | **Yes** |
| 7 | Power BI AI visuals | Key Influencers, Decomposition Tree | **Yes** |
| 8 | Copilot / ChatGPT / Claude | Explaining DAX/M, drafting insights | Partly |
| 9 | Claude Code / Codex | Python, file generation, README | Partly |
| 10 | Microsoft Word | 1-page findings report | No |
| 11 | Microsoft PowerPoint | 5–6 slide capstone deck | Partly |
| 12 | Git + GitHub | Version control and portfolio | No |

**Mac note:** Power BI Desktop is Windows-only. Use a UWGB computer lab, or Power BI web (app.powerbi.com) with the UWGB school account. Excel for Mac is fine for PivotTables and XLOOKUP; do Power Query work inside Power BI.

---

## 4. Methodologies

### Project methodology
- **CRISP-DM (simplified):** Business understanding → Data understanding → Data preparation → Modeling (data model + measures) → Evaluation (check numbers) → Deployment (dashboard + presentation).
- **Agile / Kanban style:** work in small tasks, one phase at a time, tracked in PROGRESS.md (To Do → Doing → Done). Each phase ends with a working, committed result.
- **Timeboxing:** every phase has a time limit (see Section 6).

### Data modeling methodology
- **Kimball star schema:** one fact table (events) + dimension tables (descriptions).
- **Single source of truth:** all KPIs are DAX measures, not calculated in visuals.
- **Date table:** a dedicated calendar table, marked as a Date Table in Power BI.

### Analysis methods
| No. | Method | Question it answers | Where |
|---|---|---|---|
| 1 | Descriptive statistics | What do sales, profit, delays look like? | Python, Excel |
| 2 | Data quality profiling | Missing values, duplicates, wrong types? | Python |
| 3 | Trend analysis | Are sales and late rates rising or falling? | Power BI line charts |
| 4 | Segmentation | Which region / mode / segment is best or worst? | Pivots, matrix |
| 5 | Variance analysis | Real vs. scheduled shipping days | DAX + column chart |
| 6 | Pareto (80/20) | Do few products drive most profit? | Pareto chart |
| 7 | Correlation | Does discount rate reduce profit? | Scatter plot, Python |
| 8 | Root-cause drill-down | Why is one region late? | Decomposition Tree, Key Influencers |
| 9 | KPI vs. target | Gap between on-time % and a 90% target | KPI cards |
| 10 | Period comparison | Month-over-month, year-over-year | DAX time intelligence |

### Visualization principles
- One message per visual; title states the insight (e.g., "Standard Class is late most often").
- Use bar charts for comparisons, lines for time, maps for geography, scatter for relationships.
- One color theme; red only for "bad" (late, loss).
- Units on every axis; no 3D charts; no pie charts with more than 4 slices.

---

## 5. Architecture (data flow)

```
Kaggle CSV
   │
   ├─► Python (pandas): profile data, find issues, export 5,000-row sample
   │        └─► Excel: PivotTables, XLOOKUP, conditional formatting, charts
   │
   └─► Power BI
         ├─ Power Query: clean, type, add columns
         ├─ Data model: FactOrders + DimProduct, DimCustomer, DimGeography, DimShipping, DimDate
         ├─ DAX measures: KPIs
         └─ Dashboard: 3 pages
               └─► Findings → Word report + PowerPoint deck → GitHub
```

---

## 6. Phases (with timeboxes)

### Phase 0 — Setup (≤ 1 hr)
- Create GitHub repo `supply-chain-dashboard` with folder structure (Section 9).
- Download dataset; confirm Power BI access (lab or web).
- **Done when:** repo exists, data opens, Power BI opens.

### Phase 1 — Data understanding (Python) (≤ 2 hrs)
- Load CSV with `encoding="latin-1"`.
- Report: row/column count, dtypes, nulls per column, duplicates, value counts for Delivery Status and Shipping Mode, min/max dates.
- Write a `data/DATA_DICTIONARY.md` (column → meaning → keep/drop).
- List 5 data-quality issues in PROGRESS.md.
- Export `data/sample_5000.csv` (random, fixed seed).
- **Done when:** notebook runs top to bottom; dictionary + issues written.

### Phase 2 — Excel analysis (≤ 4 hrs)
- Pivot 1: Late rate by Shipping Mode.
- Pivot 2: Late rate by Order Region.
- Pivot 3: Sales and Profit by Category Name.
- XLOOKUP: small lookup table (e.g., Region → Target On-Time %), pulled into main sheet.
- Conditional formatting: late orders red, negative profit orange.
- Charts: column (late % by mode), line (monthly sales).
- "Findings" tab with 3 bullet observations.
- **Done when:** workbook saved in `excel/` with all features working.

### Phase 3 — Power Query cleaning (≤ 4 hrs)
- Set data types (dates, decimals, whole numbers).
- Remove dropped columns (Section 2).
- Handle blanks; remove exact duplicates.
- Add columns:
  - `Shipping Delay Days` = Days for shipping (real) − Days for shipment (scheduled)
  - `Is Late` = 1 if Delivery Status = "Late delivery", else 0
  - `Order Date` (date only), `Order Month`, `Order Year`
- Rename columns to clean names.
- Document each applied step in `powerbi/POWER_QUERY_STEPS.md`.
- **Done when:** clean table loads with no errors.

### Phase 4 — Data model (≤ 3 hrs)
- Build tables (Power Query references / duplicates + Remove Duplicates):
  - **FactOrders:** Order Item Id, Order Id, keys, Sales, Profit, Quantity, Discount Rate, Days real, Days scheduled, Shipping Delay Days, Is Late, Order Date
  - **DimProduct:** Product key, Product Name, Category Name, Department Name
  - **DimCustomer:** Customer Id, Customer Segment
  - **DimGeography:** geo key, Market, Order Region, Order Country
  - **DimShipping:** Shipping Mode
  - **DimDate:** created with DAX `CALENDAR()`, columns Year, Month, Month Name, Quarter; mark as Date Table
- Relationships: each Dim → FactOrders, one-to-many, single direction.
- **Done when:** a slicer on any dimension filters a FactOrders visual correctly.

### Phase 5 — DAX measures (≤ 5 hrs)
Create a `_Measures` table. Comment every measure.

```DAX
Total Sales = SUM ( FactOrders[Sales] )
Total Profit = SUM ( FactOrders[Order Profit] )
Profit Margin % = DIVIDE ( [Total Profit], [Total Sales] )
Total Orders = DISTINCTCOUNT ( FactOrders[Order Id] )
Late Orders = CALCULATE ( DISTINCTCOUNT ( FactOrders[Order Id] ), FactOrders[Is Late] = 1 )
Late Order Rate % = DIVIDE ( [Late Orders], [Total Orders] )
On-Time Delivery % = 1 - [Late Order Rate %]
Avg Shipping Delay (days) = AVERAGE ( FactOrders[Shipping Delay Days] )
Sales LM = CALCULATE ( [Total Sales], DATEADD ( DimDate[Date], -1, MONTH ) )
Sales MoM % = DIVIDE ( [Total Sales] - [Sales LM], [Sales LM] )
Sales LY = CALCULATE ( [Total Sales], SAMEPERIODLASTYEAR ( DimDate[Date] ) )
Sales YoY % = DIVIDE ( [Total Sales] - [Sales LY], [Sales LY] )
Product Profit Rank = RANKX ( ALL ( DimProduct[Product Name] ), [Total Profit] )
On-Time Target = 0.90
On-Time Gap = [On-Time Delivery %] - [On-Time Target]
```
- Spot-check 3 measures against the Excel pivots or Python.
- **Done when:** all measures return correct values; I can explain filter context with one example.

### Phase 6 — Dashboard (≤ 5 hrs)
**Page 1 – Executive Overview**
- KPI cards: Total Sales, Total Profit, Profit Margin %, On-Time Delivery %, Avg Shipping Delay
- Line: monthly Sales and Profit
- Map: Sales by Order Country
- Slicers: Year, Market, Customer Segment

**Page 2 – Delivery Performance**
- Stacked bar: Delivery Status by Shipping Mode
- Matrix heat map: Late Order Rate % by Order Region × Shipping Mode
- Clustered column: Avg real vs. scheduled shipping days by Shipping Mode
- **Key Influencers** visual: what drives `Is Late`
- KPI card: On-Time Gap vs. 90% target

**Page 3 – Product & Profit**
- Pareto chart: cumulative profit % by product
- Bar: Top 10 and Bottom 10 products by profit
- Scatter: Discount Rate vs. Profit (by product)
- **Decomposition Tree:** Total Profit → Category → Region → Product

**Polish:** drill-through page for a selected region, tooltips, one theme, insight-style titles.
- **Done when:** all 3 pages work with slicers; screenshots saved in `powerbi/screenshots/`.

### Phase 7 — Insights (≤ 2 hrs)
- Write 3–5 findings in `report/FINDINGS.md` using the format:
  **Finding + number + recommendation.**
- Verify every number on the dashboard.
- **Done when:** findings are written and verified.

### Phase 8 — Word report + PowerPoint deck (≤ 4 hrs)
**Word (1 page):** Goal · Data · Method · Top findings · Recommendations · Limitations.

**PowerPoint (5–6 slides):**
1. Problem and business questions
2. Data and approach (data flow diagram)
3. Delivery finding (dashboard screenshot)
4. Profit finding (dashboard screenshot)
5. Recommendations
6. Limitations and next steps

- **Done when:** both exported to PDF as well.

### Phase 9 — Publish (≤ 1 hr)
- README with: goal, tools, screenshots, findings, how to open the .pbix, link to dataset.
- Final commit, set repo public, pin on GitHub profile.
- **Done when:** a stranger can understand the project in 2 minutes.

---

## 7. Timeline
| No. | Day | Phase |
|---|---|---|
| 1 | Day 1 | Phase 0 + Phase 1 |
| 2 | Day 2 | Phase 2 (Excel) |
| 3 | Days 3–4 | Phase 3 + Phase 4 |
| 4 | Days 5–6 | Phase 5 (DAX) |
| 5 | Days 7–8 | Phase 6 (Dashboard) |
| 6 | Day 9 | Phase 7 + Word report |
| 7 | Day 10 | PowerPoint + Phase 9 |
Hard stop: Day 14.

---

## 8. Fallbacks (use when stuck — see GOAL.md three-strike rule)
| No. | Problem | Fallback |
|---|---|---|
| 1 | No Windows / Power BI Desktop access | Use Power BI web with UWGB account; if blocked, use a campus lab |
| 2 | Full CSV too slow on 8 GB RAM | Filter to 2016–2017 in Power Query, or use a 50,000-row sample |
| 3 | Key Influencers visual unavailable | Use a matrix + Decomposition Tree instead |
| 4 | Time-intelligence DAX returns blanks | Check DimDate is marked as Date Table and related to Order Date |
| 5 | Star schema too confusing | Keep one cleaned table + DimDate only, finish dashboard, refactor later |
| 6 | Map visual disabled | Use a bar chart by Order Region |
| 7 | Pareto chart hard | Use sorted bar chart + cumulative % line in a combo chart |

---

## 9. Repo structure
```
supply-chain-dashboard/
├── README.md
├── GOAL.md
├── PLAN.md
├── AGENTS.md
├── CLAUDE.md
├── PROGRESS.md
├── .gitignore
├── data/
│   ├── README.md            (dataset link + license note, no raw CSV)
│   ├── DATA_DICTIONARY.md
│   └── sample_5000.csv      (optional, small)
├── python/
│   └── 01_profile_data.ipynb
├── excel/
│   └── supply_chain_analysis.xlsx
├── powerbi/
│   ├── supply_chain_dashboard.pbix
│   ├── POWER_QUERY_STEPS.md
│   ├── DAX_MEASURES.md
│   └── screenshots/
├── report/
│   ├── FINDINGS.md
│   ├── findings_report.docx
│   └── findings_report.pdf
└── presentation/
    ├── capstone_deck.pptx
    └── capstone_deck.pdf
```

---

## 10. Interview prep checklist
- [ ] Explain the star schema and why I split the data
- [ ] Explain filter context with the On-Time Delivery % measure
- [ ] Walk through 3 DAX measures without notes
- [ ] Describe 1 data-quality issue and the fix
- [ ] State my top finding with its number
- [ ] Explain how I used AI and how I checked its output
- [ ] Present the deck in under 5 minutes

---

## 11. Resume bullets (fill after finishing)
**Supply Chain Performance Dashboard** – Tech: Power BI, Power Query, DAX, Excel, Python, PowerPoint
- Built a 3-page Power BI dashboard analyzing 180,000+ orders with a star-schema model and [N] DAX measures for delivery and profit KPIs.
- Found that [key insight with number] and presented recommendations to improve on-time delivery in a capstone-style report.
