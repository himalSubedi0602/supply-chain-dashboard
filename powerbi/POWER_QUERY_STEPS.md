# Power Query Steps: cleaning the DataCo data

**Input:** `data/DataCoSupplyChainDataset.csv`: 180,519 rows × 53 columns, raw.
**Output:** query **FactOrders**: 180,519 rows × 35 columns, clean. It is loaded into `data/supply_chain_model.xlsx`.
**Recipe:** [`power_query/FactOrders.pq`](power_query/FactOrders.pq) (M code). Paste it into the Power Query Advanced Editor.

## Where it runs and why
Power BI Desktop is Windows-only. On a Free license, Power BI on the web cannot run Power Query: Dataflow Gen2 needs a paid Fabric capacity, and Dataflow Gen1 is not offered. So the cleaning runs in **Power Query inside Excel for Mac**. That is the same engine and the same M language as Power BI. The clean table is then loaded into Power BI on the web.

## The steps
| No. | Applied step | What it does | Why |
|---|---|---|---|
| 1 | Source | Reads the CSV with **Encoding 1252** (Western European) | The file stores "é" and "ñ" as latin-1. Without this, "México" becomes "M�xico" |
| 2 | PromotedHeaders | Uses the first row as column names | |
| 3 | RemovedColumns | Drops 22 columns | 6 exact copies, 5 private, 3 empty or constant, 8 not needed (see `data/DATA_DICTIONARY.md`) |
| 4 | ChangedTypes | Sets number, whole number, text and date/time types, with culture **en-US** | Dates were stored as text. en-US reads them as month/day/year |
| 5 | CleanText, TrimmedText | Removes spaces at the start and end, and double spaces inside, in 12 text columns | "US Center " and "US Center" would count as two regions; "Toys " and "Toys" as two products |
| 6 | CountryNames, MergedCountries, ExpandedCountries, RemovedSpanishCountry | Looks up each Spanish country name in a 164-row table and replaces it with the English name | The map visual does not recognize "Francia" or "Estados Unidos" |
| 7 | RenamedColumns | Gives 15 columns clear names | "Order Profit Per Order" is really profit **per item** → Item Profit. Sales → Gross Sales, Order Item Total → Net Sales, … |
| 8 | AddedOrderDate, AddedShipDate | Date only, without the time | Days are enough, and the calendar table joins on dates |
| 9 | AddedOrderYear, AddedOrderMonth | Year, and first day of the month | Grouping by year and month |
| 10 | AddedDelay | Shipping Delay Days = Days Real − Days Scheduled | Positive = late, 0 = on time, negative = early |
| 11 | AddedIsCanceled | 1 if Delivery Status = "Shipping canceled", else 0 | Canceled shipments are left out of the late rate (Phase 1 decision) |
| 12 | RemovedDateTimes | Drops the original date-and-time columns | Replaced by Order Date and Ship Date |
| 13 | RemovedBlankKeys, RemovedDuplicates | Removes rows with no Order Item Id, then keeps one row per Order Item Id | Safety checks. The raw data had none, but the recipe guards against them on refresh |
| 14 | ReorderedColumns, SortedRows | Puts columns in a tidy order and sorts by date | Easier to read |

## Problems we hit
1. **Encoding.** The recipe Excel generated automatically had no encoding, so accented letters would break. Fix: `Encoding = 1252`.
2. **"An on-premises data gateway is required to connect."** Excel for Mac only connects to a file path written out in full, and only one file per query. The first version built the path from two pieces and also read a second file, the country list. Fix: a full path, with the country list typed into the query as a table (`#table`). The list is also kept in `data/country_names.csv`.

## Checks: Excel result vs Python on the raw file
| Check | Python (raw CSV) | Power Query result | Match |
|---|---|---|---|
| Rows | 180,519 | 180,519 | ✅ |
| Columns | 31 kept + 4 new = 35 | 35 | ✅ |
| Sum of Net Sales | 33,054,402.38 | 33,054,402.38 | ✅ |
| Sum of Item Profit | 3,966,902.97 | 3,966,902.97 | ✅ |
| Late rows (Is Late = 1) | 98,977 | 98,977 | ✅ |
| Canceled rows | 7,754 | 7,754 | ✅ |
| Sum of Shipping Delay Days | 102,139 | 102,139 | ✅ |
| Duplicate Order Item Ids | 0 | 0 | ✅ |
| Blank Order Country (translation missed) | n/a | 0, all 164 countries translated | ✅ |
| Text with extra spaces (Region, Category, Department, Product) | 13 values | 0 | ✅ |
| Blank cells in any column | n/a | 0 | ✅ |
| Order Date range | Jan 1, 2015 – Jan 31, 2018 | Jan 1, 2015 – Jan 31, 2018 | ✅ |

## How to refresh
If the raw CSV changes, open `data/supply_chain_model.xlsx` and choose **Data → Refresh All**. Every step runs again automatically.
