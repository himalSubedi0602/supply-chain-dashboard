// DimGeography: one row per country + region (167 rows). Key: Geo Key.
// Same Geo Key formula as in FactOrders, so the two tables can be connected.
let
    Source = CleanOrders,
    AddedGeoKey = Table.AddColumn(Source, "Geo Key", each [Order Country] & " | " & [Order Region], type text),
    KeptColumns = Table.SelectColumns(AddedGeoKey, {"Geo Key", "Market", "Order Region", "Order Country"}),
    RemovedDuplicates = Table.Distinct(KeptColumns, {"Geo Key"}),
    SortedRows = Table.Sort(RemovedDuplicates, {{"Market", Order.Ascending}, {"Order Region", Order.Ascending}, {"Order Country", Order.Ascending}})
in
    SortedRows
