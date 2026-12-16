# Findings

**Data:** 180,519 item rows from 65,752 orders, Jan 2015 to Jan 2018 (DataCo supply chain dataset).
**Delivery rates** leave out canceled orders, so they cover 62,897 orders.
**The 90% on-time target** is an assumption made for this project, not a company figure.

## 1. Shipping mode matters far more than region
**Finding:** Most orders arrive late, and the shipping mode makes the biggest difference.

**Numbers:** 57.3% of orders are late. By shipping mode the late rate runs from 39.8% to 100%. By region it only runs from 52.6% to 60.0%. First Class and Second Class are 35% of orders but 54% of all late orders.

**Recommendation:** Fix First Class and Second Class before starting any region projects.

## 2. First Class promises something it never delivers
**Finding:** Every First Class order is late, always by one day.

**Numbers:** All 9,602 First Class orders were promised in 1 day and took exactly 2.

**Recommendation:** Change the First Class promise from 1 day to 2. This is likely easier than speeding up the process. If delivery times stayed the same, overall on-time delivery would rise from 42.7% to 58.0%.

**Keep in mind:** This makes the promise honest, but packages don't arrive any sooner. Check first how customers would react to a 2-day promise.

## 3. Eight products make most of the profit
**Finding:** Profit depends on a small group of products.

**Numbers:** 8 of 118 products make 84.8% of the profit. The 58 lowest-earning products together make only 1.8%. Markets and customer segments all have similar profit margins (11.5% to 12.4%), so none stands out.

**Recommendation:** Keep the top 8 in stock and protect their supply. Review the lowest earners and drop the ones with no good reason to stay.

**Keep in mind:** Many low earners were sold in only a few months, so check whether a product is new or seasonal before dropping it.

## 4. Nearly 1 in 5 item sales loses money
**Finding:** The losses are spread evenly, so no single product, market or discount level explains them.

**Numbers:** 18.7% of item rows lose money, $3.88M in total. Each of the top 8 products loses money on 18.5% to 18.9% of its rows. Just 3.5% of rows (6,301) lost more than the full sale amount, and they make up 53% of all losses.

**Recommendation:** Don't cut products to fix this, because the 8 products with the biggest losses are also the 8 that earn the most. Review the 6,301 worst sales first, looking for pricing mistakes or unusual costs.

## How things changed over time
From Jan 2015 to Sep 2017, sales, profit and on-time delivery were all steady:
- **Sales** averaged $0.93M a month, between $0.83M and $1.03M.
- **Profit** averaged $0.11M a month, between $0.09M and $0.13M.
- **On-time delivery** was 42.8% in 2015, 42.4% in 2016 and 43.1% in Jan–Sep 2017. Late delivery is a constant problem, not a new one.

## Limits
- The data looks computer-generated. For example, First Class always takes exactly 2 days. Treat the findings as a demonstration of method, not as facts about a real company.
- Most months have orders from only one market, so markets are not compared over time.
- Data after Sep 2017 is incomplete, so trends stop there.
- The data shows what goes together, not why. It has no reasons for late deliveries or losses.
