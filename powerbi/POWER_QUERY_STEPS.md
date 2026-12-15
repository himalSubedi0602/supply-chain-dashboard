# Power Query Steps: cleaning the DataCo data

**Input:** `data/DataCoSupplyChainDataset.csv`: 180,519 rows × 53 columns, raw.
**Output:** query **FactOrders**: 180,519 rows × 35 columns, clean. It is loaded into `data/supply_chain_model.xlsx`.
**Recipe:** [`power_query/CleanOrders.pq`](power_query/CleanOrders.pq) (M code). Paste it into the Power Query Advanced Editor. (Named FactOrders in Phase 3; renamed CleanOrders in Phase 4, when it became the staging table for the star schema.)

## The cleaning in plain words
Think of the raw data as a big messy notebook someone handed you. Cleaning gets it ready so the numbers can be trusted.

1. **Read it in the right alphabet.** The file stores "é" and "ñ" in an old format. Without saying which one, "México" becomes "M�xico".
2. **Use the first line as headings.** Line 1 holds the column names, not data.
3. **Throw out 22 columns:** 6 copies, 5 private (names, emails, passwords, streets), 3 empty or useless, and 8 not needed for our questions.
4. **Say what kind of thing each column is.** "1/31/2018" looked like words, not a date, so the computer couldn't group by month. Now each column is labeled as a date, money, a whole number or text.
5. **Cut off invisible extra spaces.** "US Center " and "US Center" look the same to us but are two different places to a computer. (Found in an Excel pivot in Phase 2.)
6. **Translate countries to English.** "Francia" → France. A lookup list of all 164 countries, like XLOOKUP, so the map understands them.
7. **Give columns honest names.** "Order Profit Per Order" was really per item → **Item Profit**. Sales before discount → **Gross Sales**. After discount → **Net Sales**.
8. **Add helper columns:** Order Date and Ship Date (no time), Order Year, Order Month, Shipping Delay Days (actual − promised; positive = late), and Is Canceled (1/0, so canceled orders can be left out of the late rate).
9. **Safety checks.** Remove rows with no ID and repeated rows. There were none, but the recipe guards against them.
10. **Tidy up.** Sensible column order, sorted by date.

**Result:** 53 messy columns → 35 clean ones. All 180,519 rows kept, and totals match the raw file to the cent.
**Why Power Query:** every step is recorded like a recipe. When new data arrives, **Refresh** repeats them all automatically.

**Interview version:** *"I used Power Query to fix the text encoding, drop 22 unneeded or private columns, set data types, trim hidden spaces, translate country names with a lookup, rename misleading columns, and add helper columns like delay days and a canceled flag. Then I checked the totals against the raw file."*

## Where it runs and why
Power BI Desktop is Windows-only. On the web with a Free license, Dataflow Gen2 needs a paid Fabric capacity and Dataflow Gen1 was not offered. (The web model editor does have a **Transform data** button, noticed later in Phase 5. We have not tested it.) We chose the route we knew would work: the cleaning runs in **Power Query inside Excel for Mac**. That is the same engine and the same M language as Power BI. The clean table is then loaded into Power BI on the web.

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
