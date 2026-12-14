// DimCustomer: one row per customer (20,652 rows). Key: Customer Id.
let
    Source = CleanOrders,
    KeptColumns = Table.SelectColumns(Source, {"Customer Id", "Customer Segment"}),
    RemovedDuplicates = Table.Distinct(KeptColumns, {"Customer Id"}),
    SortedRows = Table.Sort(RemovedDuplicates, {{"Customer Id", Order.Ascending}})
in
    SortedRows
