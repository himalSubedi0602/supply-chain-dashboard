// DimProduct: one row per product (118 rows). Key: Product Id.
let
    Source = CleanOrders,
    KeptColumns = Table.SelectColumns(Source, {
        "Product Id", "Product Name", "Category Id", "Category Name", "Department Id", "Department Name"
    }),
    // Keep one row per Product Id, like making a contact list from an attendance book.
    RemovedDuplicates = Table.Distinct(KeptColumns, {"Product Id"}),
    SortedRows = Table.Sort(RemovedDuplicates, {{"Product Id", Order.Ascending}})
in
    SortedRows
