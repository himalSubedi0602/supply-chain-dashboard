# Data Dictionary: DataCoSupplyChainDataset.csv

**Size:** 180,519 rows × 53 columns
**One row** = one item in an order (65,752 orders in total)

We **keep 31 columns** and **drop 22**. The dropping happens in Power Query (Phase 3).

Where the meanings come from: the dataset's own `DescriptionDataCoSupplyChain.csv`.
Where the notes come from: our checks in `python/01_profile_data.ipynb`.

---

## Part 1: Columns we keep (31)

### Order
| Original name | New name | Meaning |
|---|---|---|
| Order Item Id | Order Item Id | ID of one item line. Unique on every row |
| Order Id | Order Id | ID of the whole order (1–5 items) |
| order date (DateOrders) | Order DateTime | When the order was placed |
| Order Status | Order Status | COMPLETE, PENDING, CANCELED, … |

### Delivery
| Original name | New name | Meaning |
|---|---|---|
| Days for shipping (real) | Days Real | Days the shipment actually took |
| Days for shipment (scheduled) | Days Scheduled | Days it was supposed to take |
| Delivery Status | Delivery Status | Advance, Late, On time, Canceled |
| Late_delivery_risk | Is Late | 1 = late, 0 = not late |
| shipping date (DateOrders) | Ship DateTime | When it shipped |
| Shipping Mode | Shipping Mode | Standard, Second, First, Same Day |

### Money
| Original name | New name | Meaning |
|---|---|---|
| Sales | Gross Sales | Price × quantity, **before** discount |
| Order Item Discount | Discount Amount | Discount in $ |
| Order Item Discount Rate | Discount Rate | Discount as a share (0 to 0.25) |
| Order Item Total | Net Sales | Sales **after** discount |
| Order Profit Per Order | Item Profit | Profit for this item (not the whole order!) |
| Order Item Profit Ratio | Profit Ratio | Profit ÷ Net Sales |
| Order Item Product Price | Unit Price | Price of one unit |
| Order Item Quantity | Quantity | Units bought (1–5) |

### Product
| Original name | New name | Meaning |
|---|---|---|
| Product Card Id | Product Id | Product ID (118 products) |
| Product Name | Product Name | Product name |
| Category Id | Category Id | Category ID (50 categories) |
| Category Name | Category Name | Category name |
| Department Id | Department Id | Department ID (11 departments) |
| Department Name | Department Name | Department name |

### Customer
| Original name | New name | Meaning |
|---|---|---|
| Customer Id | Customer Id | Customer ID (20,652 customers) |
| Customer Segment | Customer Segment | Consumer, Corporate, Home Office |

### Geography (where the order is delivered)
| Original name | New name | Meaning |
|---|---|---|
| Market | Market | 5 markets: Africa, Europe, LATAM, Pacific Asia, USCA |
| Order Region | Order Region | 23 world regions |
| Order Country | Order Country | 164 countries (**in Spanish**, translate) |
| Order State | Order State | State (optional) |
| Order City | Order City | City (optional) |

---

## Part 2: Columns we drop (22)

### Exact copies of another column
| Column | Copy of |
|---|---|
| Benefit per order | Order Profit Per Order |
| Sales per customer | Order Item Total |
| Product Price | Order Item Product Price |
| Order Item Cardprod Id | Product Card Id |
| Product Category Id | Category Id |
| Order Customer Id | Customer Id |

### Private customer details
| Column | Why |
|---|---|
| Customer Fname | Private name |
| Customer Lname | Private name |
| Customer Email | Masked ("XXXXXXXXX") |
| Customer Password | Masked ("XXXXXXXXX") |
| Customer Street | Private address |

### Empty or always the same
| Column | Why |
|---|---|
| Product Description | 100% blank |
| Order Zipcode | 86% blank |
| Product Status | Always 0 |

### Not needed for our 4 questions
| Column | Why |
|---|---|
| Type | Payment type (DEBIT, CASH, …) |
| Product Image | Link to a picture |
| Customer City | We use where orders go, not where customers are |
| Customer State | Same reason (also 3 broken rows) |
| Customer Zipcode | Same reason |
| Customer Country | Same reason (only "EE. UU." and Puerto Rico) |
| Latitude / Longitude | Store location, not delivery location |

---

## Part 3: Watch out for

1. **"Order Profit Per Order" is per item, not per order.** Renamed to Item Profit.
2. **Dates are stored as text.** Convert them to Date/Time.
3. **Country names are in Spanish.** Translate them so the map works.
4. **Some text has extra spaces** (at the end, or double inside): 3 regions ("US Center ", "West of USA ", "South of  USA "), 5 categories ("Cameras ", "As Seen on  TV!", …), 1 department ("Health and Beauty "), 4 product names ("Toys ", …). Trim and clean them.
5. **"Late delivery"** always means real days > scheduled days.
6. **Scheduled days are fixed per mode:** Same Day 0, First 1, Second 2, Standard 4.
7. **Late_delivery_risk = 0 for canceled rows**, even though they weren't on time.

---

## Part 4: Notes for the data model (Phase 4)

| Table | Key | Note |
|---|---|---|
| DimProduct | Product Id | A product never changes category or department |
| DimCustomer | Customer Id | A customer has one segment |
| DimGeography | Country + Region | The United States has 4 regions, so country alone isn't unique |
| DimShipping | Shipping Mode | 4 modes |

"Electronics" appears under 2 departments (Footwear and Outdoors). That's fine, because each *product* still has exactly one department.
