// FactOrders: the fact table of the star schema (Phase 4).
// One row = one item in an order. Keeps IDs (keys), dates and numbers;
// descriptions (product names, segment, region, ...) live in the Dim tables instead.
let
    Source = CleanOrders,

    // Geography key: country alone is not unique (United States has 4 regions),
    // so the key combines country and region, e.g. "United States | West of USA".
    AddedGeoKey = Table.AddColumn(Source, "Geo Key", each [Order Country] & " | " & [Order Region], type text),

    // Remove the descriptive columns that now live in the Dim tables
    // (and Year/Month, which DimDate will provide).
    RemovedDimColumns = Table.RemoveColumns(AddedGeoKey, {
        "Customer Segment",
        "Product Name", "Category Id", "Category Name", "Department Id", "Department Name",
        "Market", "Order Region", "Order Country", "Order State", "Order City",
        "Order Year", "Order Month"
    }),

    ReorderedColumns = Table.ReorderColumns(RemovedDimColumns, {
        "Order Item Id", "Order Id", "Order Date", "Ship Date",
        "Customer Id", "Product Id", "Geo Key", "Shipping Mode",
        "Order Status", "Delivery Status", "Is Late", "Is Canceled",
        "Days Real", "Days Scheduled", "Shipping Delay Days",
        "Quantity", "Unit Price", "Gross Sales", "Discount Rate", "Discount Amount",
        "Net Sales", "Item Profit", "Profit Ratio"
    })
in
    ReorderedColumns
