# Dashboard guide

What is on each page, why it's there, and the numbers it should show.
"Expected" numbers were calculated separately in Python.

**Two rules for every page**
- Canceled orders are left out of late and on-time rates.
- Chart titles describe the full data, with no slicer selected.

## Page 1: Executive Overview
**Question it answers:** how is the business doing overall?

| Visual | Built from | Expected, no filters |
|---|---|---|
| 5 cards | Total Sales, Total Profit, Profit Margin %, On-Time Delivery %, Avg Shipping Delay (days) | 33.05M, 3.97M, 12.0%, 42.7%, 0.57 |
| Line chart | Year Month by Total Sales and Total Profit, filter *on this visual*: In Trend Window = Yes | 33 months, 2015-01 to 2017-09, about $0.93M a month |
| Map | Order Country, bubble size = Total Sales | US 4.39M, France 2.59M, Mexico 2.37M |
| 3 slicers | Year, Market, Customer Segment | |

**With 2016 selected:** 11.06M, 1.31M, 11.85%, 42.4%, 0.57.

## Page 2: Delivery Performance
**Question it answers:** why are orders late?

| Visual | Built from |
|---|---|
| Card | On-Time Gap |
| 100% stacked bar | Shipping Mode by Delivered Orders, split by Delivery Status |
| Column chart | Shipping Mode by average Days Real and average Days Scheduled, filter: Is Canceled = 0 |
| Matrix heat map | Order Region × Shipping Mode, value = Late Order Rate % |
| Key influencers | Is Late, explained by Shipping Mode, Market, Customer Segment and Category Name, filter: Is Canceled = 0 |

**Expected, no filters** (On-Time Gap: −47.3%)

| Shipping Mode | Early | On time | Late | Real days | Promised days |
|---|---|---|---|---|---|
| First Class | 0% | 0% | 100% | 2.00 | 1 |
| Same Day | 0% | 51.6% | 48.4% | 0.48 | 0 |
| Second Class | 0% | 20.0% | 80.0% | 3.99 | 2 |
| Standard Class | 40.2% | 20.0% | 39.8% | 3.99 | 4 |

**Matrix totals:** lowest region Canada 52.6%, highest Central Africa 60.0%, all 57.3%.
**Careful:** some cells have very few orders (Same Day in Canada is only 11), so don't read much into them.

**With 2016 selected:** gap −47.6%; late rates First 100%, Same Day 45.2%, Second 80.1%, Standard 40.4%.

**Key influencers in plain words:** Power BI compares groups and says which one goes with more late rows. It shows a *link*, not proof of a cause.
Python expects First Class about 2.0 times and Second Class about 1.5 times as likely to be late as all other modes together.
We don't give it Days Real, Shipping Delay Days or Delivery Status, because they already contain the answer.

## Page 3: Product & Profit
**Question it answers:** where does the profit come from?

| Visual | Built from |
|---|---|
| Pareto chart | Top 15 products: columns = Total Profit, line = Cumulative Profit % |
| Bottom 10 bar chart | The 10 products with the least profit |
| Scatter chart | Discount Rate by Profit Margin %, one dot per discount level |
| Decomposition tree | Total Profit, split by Category Name, Order Region, Product Name |

**Two changes from PLAN.md**
- **No separate Top 10 chart.** The Pareto already shows the top 15 in order.
- **Scatter uses discount levels, not products.** Almost every product has an average discount near 10%, so a dot per product would show no pattern.

**What is a Pareto chart?** Products are lined up from most to least profit, and a line adds them up as it goes. *Like counting a team's points starting with the best scorer: you quickly see that a few players score most of them.*

**Expected, no filters**

| Product rank | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|
| Cumulative Profit % | 19.1 | 31.5 | 42.3 | 51.9 | 60.7 | 68.9 | 76.9 | 84.8 | 89.7 | 93.1 |

- **Bottom 10:** runs from 479.28 down to −965.12. Only 3 products lose money: SOLE E25 Elliptical (−169.56), Bushnell Pro X7 rangefinder (−255.95) and SOLE E35 Elliptical (−965.12).
- **Scatter:** 18 dots. Margin is 13.1% with no discount, 10.8% at a 20% discount (the lowest) and 12.5% at 25%.
- **Decomposition tree:** Fishing 756.2K is the top category. Inside Fishing, Central America 134.3K is the top region.

**With 2016 selected:** the top product is still the Field & Stream safe (279.9K, 21.4%), and the top 8 reach 92.5%. Fishing's top region becomes East of USA (37.6K).
**In 2016 no product loses money** (the lowest earns 194.05), and margin at a 20% discount is 9.5%. So the titles "Only 3 products lose money overall" and "11–13%" are only true for all years together.
