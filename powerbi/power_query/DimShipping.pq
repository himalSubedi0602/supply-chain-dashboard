// DimShipping: one row per shipping mode (4 rows). Key: Shipping Mode.
let
    Source = CleanOrders,
    KeptColumns = Table.SelectColumns(Source, {"Shipping Mode", "Days Scheduled"}),
    RemovedDuplicates = Table.Distinct(KeptColumns, {"Shipping Mode"}),
    // The promised number of days is fixed per mode, so it describes the mode.
    RenamedColumns = Table.RenameColumns(RemovedDuplicates, {{"Days Scheduled", "Promised Days"}}),
    // Sort Order lets charts show modes fastest -> slowest instead of A -> Z.
    AddedSortOrder = Table.AddColumn(RenamedColumns, "Sort Order", each
        if [Shipping Mode] = "Same Day" then 1
        else if [Shipping Mode] = "First Class" then 2
        else if [Shipping Mode] = "Second Class" then 3
        else 4, Int64.Type),
    SortedRows = Table.Sort(AddedSortOrder, {{"Sort Order", Order.Ascending}})
in
    SortedRows
