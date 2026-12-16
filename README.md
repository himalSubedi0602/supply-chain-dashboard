# Supply Chain Performance Dashboard

**Why are deliveries late, and where does the profit come from?**
I analyzed 180,519 item rows from 65,752 supply chain orders, from raw data to a Power BI dashboard, a one-page report and a short presentation.

**57.3% of orders arrive late, and shipping mode matters far more than region.**

📄 [One-page report](report/findings_report.pdf) · 📊 [Slides](presentation/capstone_deck.pdf) · 🔎 [Full findings](report/FINDINGS.md)

![Executive Overview page with total sales, profit, margin and on-time delivery](powerbi/screenshots/overview.png)

## Key findings
| What I found | The numbers | What I recommend |
|---|---|---|
| **Shipping mode matters far more than region** | Late rates run from 39.8% to 100% by mode, but only 52.6% to 60.0% by region | Fix First and Second Class before starting region projects |
| **First Class is always one day late** | All 9,602 orders were promised in 1 day and took 2 | Promise 2 days. On-time delivery would rise from 42.7% to 58.0%, though packages would not arrive sooner |
| **A few products make most of the profit** | 8 of 118 products make 84.8% | Protect supply of those 8, and review the lowest earners |
| **Nearly 1 in 5 item sales loses money** | 18.7% of rows lose $3.88M, and 6,301 sales cause 53% of it | Review those sales first for pricing mistakes or unusual costs |

## The dashboard

### Delivery Performance
First Class is late in every region. Regions all look similar.

![Delivery page with late rates by shipping mode and region](powerbi/screenshots/delivery.png)

### Product & Profit
Eight products bring in about 85% of the profit, and only three lose money overall.

![Product and profit page with a Pareto chart and the lowest-earning products](powerbi/screenshots/product_profit.png)

## How I built it
1. **Checked** the raw data in Python and wrote down its problems
2. **Explored** a 5,000-row sample in Excel with PivotTables, XLOOKUP and charts
3. **Cleaned** the full data with Power Query
4. **Modeled** it as a star schema: 1 fact table and 5 dimension tables
5. **Measured** it with 17 DAX measures, such as on-time %, margin and monthly growth
6. **Built** a 3-page Power BI dashboard with slicers
7. **Compared** the dashboard numbers with separate Python calculations

**One choice that mattered:** 2,855 orders were canceled and never delivered. Counting them would make the late rate look like 54.8% instead of 57.3%, so I left them out.

<details>
<summary><b>See the data model</b></summary>

![Star schema with FactOrders in the middle and five dimension tables around it](powerbi/screenshots/progress/03_data_model.png)

</details>

**Tools:** Python (pandas) · Excel · Power Query · Power BI · DAX · Word · PowerPoint · Git

## How I used AI
AI assistants wrote the Python checks and Power Query recipes, suggested DAX formulas, guided me through building in Power BI, and drafted the report, slides and this README. I built the Excel pivots, the data model and the dashboard, and made the final decisions. We checked the results against separate Python calculations.

## Limits
- The data looks computer-generated, so this shows a method, not facts about a real company.
- Data after September 2017 is incomplete, so trends stop there.
- Most months have orders from only one market, so I don't compare markets over time.
- The 90% on-time target is my own assumption.

## What's in this repo
| Folder | What's inside |
|---|---|
| [python/](python/) | Data check notebook and the scripts that made the Excel, Word and PowerPoint drafts |
| [excel/](excel/) | Workbook with pivots, charts and first findings |
| [powerbi/](powerbi/) | [Dashboard guide](powerbi/DASHBOARD.md), [DAX measures](powerbi/DAX_MEASURES.md), [data model](powerbi/DATA_MODEL.md), [cleaning steps](powerbi/POWER_QUERY_STEPS.md) and screenshots |
| [report/](report/) | Findings and the one-page report |
| [presentation/](presentation/) | Slides |
| [data/](data/) | Data dictionary, small sample, and where to download the full data |

The Power BI file is not in this repo yet. The screenshots above show all three pages.

## Data
Constante, F., Silva, F., & Pereira, A. (2019). *DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS*. Mendeley Data, V5. [doi.org/10.17632/8gx2fvg2k6.5](https://doi.org/10.17632/8gx2fvg2k6.5). Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). I cleaned the data and translated country names. See [data/README.md](data/README.md) for details.

## Author
Himal Subedi · [GitHub](https://github.com/himalSubedi0602) · [LinkedIn](https://www.linkedin.com/in/himal-subedi/)
