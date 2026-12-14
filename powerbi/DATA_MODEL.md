# Data Model: star schema

**Where:** Power BI web → My workspace → semantic model **Supply Chain Model**.
It was uploaded from `data/supply_chain_model.xlsx`, which Excel Power Query builds (recipes in `power_query/`). DimDate is made in Power BI with DAX (`dax/DimDate.dax`).

## The idea in plain words
One giant table repeated the same details thousands of times: "Fishing, Fan Shop" on every fishing row, "Consumer" on every row of a consumer customer. We split it into **one main table** (what happened) and **small lookup tables** (descriptions), connected by ID numbers.

It works like a school attendance book that only writes the student number, plus a separate student list that says who number 42 is. Drawn out it looks like a star: the main table in the middle, the lookup tables around it.

```
                 DimDate
              (1,461 days)
                    │ Date
 DimProduct ──── FactOrders ──── DimCustomer
  (118)  Product Id  (180,519)  Customer Id  (20,652)
                    │
 DimShipping ───────┴─────────── DimGeography
   (4)  Shipping Mode        Geo Key  (167)
```

## Tables
| Table | One row = | Rows | Key | Other columns |
|---|---|---|---|---|
| **FactOrders** | one item in an order | 180,519 | Order Item Id | Order Id, Order Date, Ship Date, 4 keys, Order Status, Delivery Status, Is Late, Is Canceled, Days Real, Days Scheduled, Shipping Delay Days, Quantity, Unit Price, Gross Sales, Discount Rate, Discount Amount, Net Sales, Item Profit, Profit Ratio |
| **DimProduct** | one product | 118 | Product Id | Product Name, Category Id, Category Name, Department Id, Department Name |
| **DimCustomer** | one customer | 20,652 | Customer Id | Customer Segment |
| **DimGeography** | one country + region pair | 167 | Geo Key ("United States \| West of USA") | Market, Order Region, Order Country |
| **DimShipping** | one shipping mode | 4 | Shipping Mode | Promised Days, Sort Order |
| **DimDate** | one day, Jan 1 2015 – Dec 31 2018 | 1,461 | Date | Year, Quarter, Month Number, Month Name, Year Month, In Trend Window. **Marked as Date table** |

**Why Geo Key and not just the country?** The United States appears in 4 regions (East, West, Central, South). A country name alone isn't unique, so the key combines country and region.

## Relationships (5, all active)
| From (many) | To (one) | Direction |
|---|---|---|
| FactOrders[Product Id] | DimProduct[Product Id] | Single |
| FactOrders[Customer Id] | DimCustomer[Customer Id] | Single |
| FactOrders[Geo Key] | DimGeography[Geo Key] | Single |
| FactOrders[Shipping Mode] | DimShipping[Shipping Mode] | Single |
| FactOrders[Order Date] | DimDate[Date] | Single |

- **Many-to-one:** one product in the list matches many sales rows, like one student matching many days in the attendance book.
- **Single direction:** picking a product filters the sales, not the other way round. This is the standard, safe setup.
- The first 4 relationships were created **automatically** by Power BI, because the ID columns have the same names. The date relationship was drawn by hand.

## Test: do slicers filter? (all values match Python)
| Filter | Card: Sum of Net Sales | Python |
|---|---|---|
| None | 33.05M | 33,054,402 ✅ |
| Market = Europe | 9.77M | 9,769,198 ✅ |
| Europe + 2016 | 684.26K | 684,255 ✅ |
| 2015 / 2016 / 2017 / 2018 | 11.09M / 11.06M / 10.61M / 297.95K | 11,089,544 / 11,055,997 / 10,610,910 / 297,952 ✅ |

The yearly totals add up to the full total, so every order found its date in the calendar.

## Known limits in Power BI web (Free license)
- **Sort by column isn't available** in the browser editor, so Month Name would sort alphabetically (Apr, Aug, Dec…). Workaround: use **Year Month** ("2016-03"), which sorts correctly as text.
- Calculated tables can be slow. Creating DimDate hung once and worked after a page refresh.
- Reports **can be saved** on the Free license (tested: "Supply Chain Test" in My workspace).
