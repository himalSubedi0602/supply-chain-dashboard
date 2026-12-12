# Supply Chain Performance Dashboard

> Why are deliveries late, and where is profit lost? An end-to-end analysis of 180,000+ supply chain orders using Python, Excel, Power Query, Power BI (DAX), Word, and PowerPoint.

![Dashboard overview](powerbi/screenshots/overview.png)

## Business questions
1. Why are deliveries late, and where is it worst?
2. Which products, regions, and customer segments make or lose money?
3. How are sales, profit, and on-time delivery changing over time?
4. What actions would improve on-time delivery and profit?

## Key findings
_Fill in after Phase 7._
1. 
2. 
3. 

## Tools
Python (pandas) · Excel (PivotTables, XLOOKUP) · Power Query · Power BI · DAX · Word · PowerPoint · Git

## Approach
1. **Profile** the data in Python and document quality issues
2. **Explore** a sample in Excel with PivotTables and charts
3. **Clean** the data in Power Query
4. **Model** it as a star schema (1 fact + 5 dimension tables)
5. **Measure** KPIs with DAX (on-time %, late rate, margin, MoM/YoY)
6. **Visualize** in a 3-page Power BI dashboard
7. **Present** findings in a 1-page report and a short deck

## Dashboard pages
| No. | Page | Shows |
|---|---|---|
| 1 | Executive Overview | KPIs, sales trend, map |
| 2 | Delivery Performance | Late rate by region and shipping mode, key influencers |
| 3 | Product & Profit | Pareto, top/bottom products, discount vs. profit |

## Repo contents
- `python/` — data profiling notebook
- `excel/` — analysis workbook
- `powerbi/` — dashboard file, Power Query steps, DAX measures, screenshots
- `report/` — findings and 1-page report
- `presentation/` — capstone-style deck

## Data
DataCo Smart Supply Chain for Big Data Analysis (Kaggle / Mendeley Data). The raw file is not included in this repo — download it from the source and place it in `data/`.

## How to open
Open `powerbi/supply_chain_dashboard.pbix` in Power BI Desktop (Windows) and point the data source to your local copy of the CSV.

## Author
Himal Subedi — [GitHub](https://github.com/himalSubedi0602) · [LinkedIn](https://www.linkedin.com/in/himal-subedi/)
