# DAX Measures

## What a measure is, in plain words
A **measure** is a saved formula that answers one question, such as "what is the on-time %?"
You write it **once**, and it **recalculates by itself** for whatever you're looking at.

It works like a scoreboard. The formula "points scored" stays the same, but if you pick Team A it shows Team A's points, and if you pick last season it shows last season's.
In Power BI: click "Europe" in a slicer and every measure instantly shows Europe's number. Click "2016" and it shows 2016.
That "what am I looking at right now" is called **filter context**.

**Why measures instead of calculating inside each chart?** One source of truth. "Profit Margin %" is defined once, so every chart, card and page uses the same math and can never disagree.

## The measures (all 17 built and checked)
| No. | Measure | Plain meaning |
|---|---|---|
| 1 | Total Sales | Money received (Net Sales, after discount) |
| 2 | Total Profit | Money kept after costs |
| 3 | Profit Margin % | Profit ÷ Sales. Out of every $100 sold, how much is kept |
| 4 | Total Orders | Number of different orders (not item rows) |
| 5 | Delivered Orders | Orders that weren't canceled |
| 6 | Late Orders | Delivered orders that arrived late |
| 7 | Late Order Rate % | Late ÷ Delivered |
| 8 | On-Time Delivery % | 100% − Late rate |
| 9 | Avg Shipping Delay (days) | On average, how many days late or early |
| 10 | Sales LM | Sales in the previous month |
| 11 | Sales MoM % | Change vs last month |
| 12 | Sales LY | Sales in the same period last year |
| 13 | Sales YoY % | Change vs last year |
| 14 | Product Profit Rank | 1 = most profitable product |
| 15 | On-Time Target | 90%, the company goal (assumption from PLAN.md) |
| 16 | On-Time Gap | How far we are from the 90% goal |
| 17 | Cumulative Profit % | Share of all profit, adding products up from the best one down |

**Changed from PLAN.md, because of the Phase 1 decisions:**
- Total Sales uses **Net Sales** (after discount), not Sales (before discount).
- The late rate divides by **Delivered Orders**, leaving canceled orders out. The plan's version divided by all orders, which makes late look lower than it is (54.8% instead of 57.3%).

## Group 1: Money
```DAX
Total Sales =
// Money received after discount
SUM ( FactOrders[Net Sales] )

Total Profit =
// Profit added up over every item row
SUM ( FactOrders[Item Profit] )

Profit Margin % =
// Out of every $1 of sales, how much is profit
DIVIDE ( [Total Profit], [Total Sales] )
```
| Measure | Python | Power BI |
|---|---|---|
| Total Sales | 33,054,402.38 | matches, within rounding ✅ |
| Total Profit | 3,966,902.97 | matches, within rounding ✅ |
| Profit Margin % | 12.0% | 0.12 ✅ |

## Group 2: Delivery
```DAX
Total Orders =
// Count each order once, even if it has several items
DISTINCTCOUNT ( FactOrders[Order Id] )

Delivered Orders =
// Orders that were not canceled
CALCULATE ( [Total Orders], FactOrders[Is Canceled] = 0 )

Late Orders =
// Orders that arrived later than promised
CALCULATE ( [Total Orders], FactOrders[Is Late] = 1 )

Late Order Rate % =
// Late orders out of all orders that were not canceled
DIVIDE ( [Late Orders], [Delivered Orders] )

On-Time Delivery % =
// Orders not late (early or on time) out of all orders that were not canceled
DIVIDE ( [Delivered Orders] - [Late Orders], [Delivered Orders] )

Avg Shipping Delay (days) =
// Average of real days minus promised days, canceled left out
CALCULATE ( AVERAGE ( FactOrders[Shipping Delay Days] ), FactOrders[Is Canceled] = 0 )
```
| Measure | Python | Power BI |
|---|---|---|
| Total Orders | 65,752 | matches ✅ |
| Delivered Orders | 62,897 | matches ✅ |
| Late Orders | 36,048 | matches ✅ |
| Late Order Rate % | 57.31% | matches, within rounding ✅ |
| On-Time Delivery % | 42.69% | matches, within rounding ✅ |
| Avg Shipping Delay (days) | 0.565 | matches, within rounding ✅ |

**Why On-Time isn't written as 1 − Late Rate:** if a slicer leaves no orders at all, 1 − blank would show 100% on time, which is wrong. This version shows blank instead.

## Group 3: Time
```DAX
Sales LM =
// Sales in the month before the one shown
CALCULATE ( [Total Sales], DATEADD ( DimDate[Date], -1, MONTH ) )

Sales MoM % =
// Change compared with last month. Blank when this month has no sales
IF (
    NOT ISBLANK ( [Total Sales] ),
    DIVIDE ( [Total Sales] - [Sales LM], [Sales LM] )
)

Sales LY =
// Sales in the same period one year earlier
CALCULATE ( [Total Sales], SAMEPERIODLASTYEAR ( DimDate[Date] ) )

Sales YoY % =
// Change compared with last year. Blank when this period has no sales
IF (
    NOT ISBLANK ( [Total Sales] ),
    DIVIDE ( [Total Sales] - [Sales LY], [Sales LY] )
)
```
**These only make sense next to a month or a year.** On a card with no date selected, they mix all the dates together.
**Use them for total sales only, up to Sep 2017.** Markets take turns, and data after Sep 2017 is incomplete.

| Month | Measure | Python | Power BI |
|---|---|---|---|
| 2016-01 | Sales LM / MoM % | 950,526.92 / −1.08% | 950,526.92 / −1.08% ✅ |
| 2016-01 | Sales LY / YoY % | 945,382.16 / −0.54% | 945,382.16 / −0.54% ✅ |
| 2017-09 | Sales LM / MoM % | 996,507.88 / 3.07% | 996,507.88 / 3.07% ✅ |
| 2017-09 | Sales LY / YoY % | 900,371.63 / 14.08% | 900,371.63 / 14.08% ✅ |

## Group 4: Targets and ranking
```DAX
On-Time Target =
// Company goal: 90% of orders on time (assumption from PLAN.md)
0.90

On-Time Gap =
// How far on-time delivery is from the goal. Negative = below the goal
IF (
    NOT ISBLANK ( [On-Time Delivery %] ),
    [On-Time Delivery %] - [On-Time Target]
)

Product Profit Rank =
// 1 = the product with the most profit. Blank on total rows
IF (
    HASONEVALUE ( DimProduct[Product Name] ),
    RANKX ( ALL ( DimProduct[Product Name] ), [Total Profit] )
)
```

| Measure | Python | Power BI |
|---|---|---|
| On-Time Target | 90% (assumption) | 0.9 ✅ |
| On-Time Gap | −47.3 points | −0.4731 ✅ |
| Product Profit Rank 1 | Field & Stream Sportsman 16 Gun Fire Safe, 756,220.77 | same ✅ |
| Product Profit Rank 118 | SOLE E35 Elliptical, −965.12 | same ✅ |

## Group 5: Pareto (added in Phase 6)
Needed for the Pareto chart on page 3. It's a new measure, so the tables and relationships don't change.
```DAX
Cumulative Profit % =
// Share of all profit made by this product plus every product that earns more
VAR ThisProfit = [Total Profit]
VAR AllProducts =
    ADDCOLUMNS ( ALL ( DimProduct[Product Name] ), "@Profit", [Total Profit] )
VAR RunningProfit =
    SUMX ( FILTER ( AllProducts, [@Profit] >= ThisProfit ), [@Profit] )
VAR AllProfit =
    SUMX ( AllProducts, [@Profit] )
RETURN
    IF (
        HASONEVALUE ( DimProduct[Product Name] ) && NOT ISBLANK ( ThisProfit ),
        DIVIDE ( RunningProfit, AllProfit )
    )
```
**In plain words:** list every product's profit, add up the ones at least as big as this one, then divide by the total.
**Why ALL:** the chart only shows 15 products, but the percentage must be out of all 118. ALL brings the hidden products back.

| Product rank | Python | Power BI |
|---|---|---|
| 1 | 19.1% | 19.1% ✅ |
| 5 | 60.7% | 60.7% ✅ |
| 8 | 84.8% | 84.8% ✅ |
| 15 | 93.1% | 93.1% ✅ |

## Filter context: one example
**Late Order Rate %** is one formula, but it gives a different answer for each filter:

| What is selected | Late Order Rate % |
|---|---|
| Nothing (everything) | 57.3% |
| First Class | 100.0% |
| Second Class | 80.0% |
| Same Day | 48.4% |
| Standard Class | 39.8% |

The formula never changes. The filter decides **which rows it sees**, and it calculates using only those rows.
