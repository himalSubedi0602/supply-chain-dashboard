// CleanOrders: Power Query (M) recipe that cleans DataCoSupplyChainDataset.csv (Phase 3).
// In Phase 4 this query was renamed from FactOrders to CleanOrders and set to "connection only":
// it is the cleaned staging table that FactOrders and the Dim tables are built from.
// Paste into Excel: Data > Get Data > Launch Power Query Editor > (query) > Advanced Editor.
// Each step is explained in powerbi/POWER_QUERY_STEPS.md.
let
    // 1. Read the CSV. The path must be written out in full: Excel for Mac cannot
    //    connect to a path that is built from pieces ("gateway required" error).
    //    Change this path if the project folder moves.
    // Encoding 1252 = Western European (same as latin-1 in Python),
    //    so "México" does not turn into "M?xico".
    Source = Csv.Document(
        File.Contents("/Users/himalsubedi/Downloads/supply-chain-dashboard/data/DataCoSupplyChainDataset.csv"),
        [Delimiter = ",", Columns = 53, Encoding = 1252, QuoteStyle = QuoteStyle.None]
    ),

    // 2. Use the first row as column names.
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),

    // 3. Drop the 22 columns we do not need (copies, private, empty, out of scope).
    RemovedColumns = Table.RemoveColumns(PromotedHeaders, {
        "Benefit per order", "Sales per customer", "Product Price", "Order Item Cardprod Id",
        "Product Category Id", "Order Customer Id",
        "Customer Fname", "Customer Lname", "Customer Email", "Customer Password", "Customer Street",
        "Product Description", "Order Zipcode", "Product Status",
        "Type", "Product Image", "Customer City", "Customer State", "Customer Zipcode",
        "Customer Country", "Latitude", "Longitude"
    }),

    // 4. Set data types. "en-US" tells Power Query the dates are month/day/year.
    ChangedTypes = Table.TransformColumnTypes(RemovedColumns, {
        {"Order Item Id", Int64.Type}, {"Order Id", Int64.Type}, {"Customer Id", Int64.Type},
        {"Product Card Id", Int64.Type}, {"Category Id", Int64.Type}, {"Department Id", Int64.Type},
        {"order date (DateOrders)", type datetime}, {"shipping date (DateOrders)", type datetime},
        {"Days for shipping (real)", Int64.Type}, {"Days for shipment (scheduled)", Int64.Type},
        {"Late_delivery_risk", Int64.Type}, {"Order Item Quantity", Int64.Type},
        {"Sales", type number}, {"Order Item Discount", type number}, {"Order Item Discount Rate", type number},
        {"Order Item Total", type number}, {"Order Profit Per Order", type number},
        {"Order Item Profit Ratio", type number}, {"Order Item Product Price", type number},
        {"Delivery Status", type text}, {"Order Status", type text}, {"Shipping Mode", type text},
        {"Customer Segment", type text}, {"Product Name", type text}, {"Category Name", type text},
        {"Department Name", type text}, {"Market", type text}, {"Order Region", type text},
        {"Order Country", type text}, {"Order State", type text}, {"Order City", type text}
    }, "en-US"),

    // 5. Clean text: remove spaces at the start/end AND double spaces inside
    //    ("US Center " -> "US Center", "South of  USA" -> "South of USA").
    CleanText = (t as nullable text) as nullable text =>
        if t = null then null
        else Text.Combine(List.Select(Text.Split(Text.Trim(t), " "), each _ <> ""), " "),
    TrimmedText = Table.TransformColumns(ChangedTypes, {
        {"Delivery Status", CleanText, type text}, {"Order Status", CleanText, type text},
        {"Shipping Mode", CleanText, type text}, {"Customer Segment", CleanText, type text},
        {"Product Name", CleanText, type text}, {"Category Name", CleanText, type text},
        {"Department Name", CleanText, type text}, {"Market", CleanText, type text},
        {"Order Region", CleanText, type text}, {"Order Country", CleanText, type text},
        {"Order State", CleanText, type text}, {"Order City", CleanText, type text}
    }),

    // 6. Translate country names: look each Spanish name up in this small table
    //    (like XLOOKUP), bring back the English name, and replace the Spanish column.
    //    The table is typed in here (copied from data/country_names.csv) because
    //    Excel for Mac cannot open a second file inside the same query.
    CountryNames = #table(
        type table [Spanish = text, English = text], {
        {"Afganistán", "Afghanistan"}, {"Albania", "Albania"}, {"Alemania", "Germany"}, {"Angola", "Angola"},
        {"Arabia Saudí", "Saudi Arabia"}, {"Argelia", "Algeria"}, {"Argentina", "Argentina"}, {"Armenia", "Armenia"},
        {"Australia", "Australia"}, {"Austria", "Austria"}, {"Azerbaiyán", "Azerbaijan"}, {"Bangladés", "Bangladesh"},
        {"Barbados", "Barbados"}, {"Baréin", "Bahrain"}, {"Belice", "Belize"}, {"Benín", "Benin"},
        {"Bielorrusia", "Belarus"}, {"Bolivia", "Bolivia"}, {"Bosnia y Herzegovina", "Bosnia and Herzegovina"}, {"Botsuana", "Botswana"},
        {"Brasil", "Brazil"}, {"Bulgaria", "Bulgaria"}, {"Burkina Faso", "Burkina Faso"}, {"Burundi", "Burundi"},
        {"Bután", "Bhutan"}, {"Bélgica", "Belgium"}, {"Camboya", "Cambodia"}, {"Camerún", "Cameroon"},
        {"Canada", "Canada"}, {"Chad", "Chad"}, {"Chile", "Chile"}, {"China", "China"},
        {"Chipre", "Cyprus"}, {"Colombia", "Colombia"}, {"Corea del Sur", "South Korea"}, {"Costa Rica", "Costa Rica"},
        {"Costa de Marfil", "Ivory Coast"}, {"Croacia", "Croatia"}, {"Cuba", "Cuba"}, {"Dinamarca", "Denmark"},
        {"Ecuador", "Ecuador"}, {"Egipto", "Egypt"}, {"El Salvador", "El Salvador"}, {"Emiratos Árabes Unidos", "United Arab Emirates"},
        {"Eritrea", "Eritrea"}, {"Eslovaquia", "Slovakia"}, {"Eslovenia", "Slovenia"}, {"España", "Spain"},
        {"Estados Unidos", "United States"}, {"Estonia", "Estonia"}, {"Etiopía", "Ethiopia"}, {"Filipinas", "Philippines"},
        {"Finlandia", "Finland"}, {"Francia", "France"}, {"Gabón", "Gabon"}, {"Georgia", "Georgia"},
        {"Ghana", "Ghana"}, {"Grecia", "Greece"}, {"Guadalupe", "Guadeloupe"}, {"Guatemala", "Guatemala"},
        {"Guayana Francesa", "French Guiana"}, {"Guinea", "Guinea"}, {"Guinea Ecuatorial", "Equatorial Guinea"}, {"Guinea-Bissau", "Guinea-Bissau"},
        {"Guyana", "Guyana"}, {"Haití", "Haiti"}, {"Honduras", "Honduras"}, {"Hong Kong", "Hong Kong"},
        {"Hungría", "Hungary"}, {"India", "India"}, {"Indonesia", "Indonesia"}, {"Irak", "Iraq"},
        {"Irlanda", "Ireland"}, {"Irán", "Iran"}, {"Israel", "Israel"}, {"Italia", "Italy"},
        {"Jamaica", "Jamaica"}, {"Japón", "Japan"}, {"Jordania", "Jordan"}, {"Kazajistán", "Kazakhstan"},
        {"Kenia", "Kenya"}, {"Kirguistán", "Kyrgyzstan"}, {"Kuwait", "Kuwait"}, {"Laos", "Laos"},
        {"Lesoto", "Lesotho"}, {"Liberia", "Liberia"}, {"Libia", "Libya"}, {"Lituania", "Lithuania"},
        {"Luxemburgo", "Luxembourg"}, {"Líbano", "Lebanon"}, {"Macedonia", "North Macedonia"}, {"Madagascar", "Madagascar"},
        {"Malasia", "Malaysia"}, {"Mali", "Mali"}, {"Marruecos", "Morocco"}, {"Martinica", "Martinique"},
        {"Mauritania", "Mauritania"}, {"Moldavia", "Moldova"}, {"Mongolia", "Mongolia"}, {"Montenegro", "Montenegro"},
        {"Mozambique", "Mozambique"}, {"Myanmar (Birmania)", "Myanmar"}, {"México", "Mexico"}, {"Namibia", "Namibia"},
        {"Nepal", "Nepal"}, {"Nicaragua", "Nicaragua"}, {"Nigeria", "Nigeria"}, {"Noruega", "Norway"},
        {"Nueva Zelanda", "New Zealand"}, {"Níger", "Niger"}, {"Omán", "Oman"}, {"Pakistán", "Pakistan"},
        {"Panamá", "Panama"}, {"Papúa Nueva Guinea", "Papua New Guinea"}, {"Paraguay", "Paraguay"}, {"Países Bajos", "Netherlands"},
        {"Perú", "Peru"}, {"Polonia", "Poland"}, {"Portugal", "Portugal"}, {"Qatar", "Qatar"},
        {"Reino Unido", "United Kingdom"}, {"República Centroafricana", "Central African Republic"}, {"República Checa", "Czech Republic"}, {"República Democrática del Congo", "Democratic Republic of the Congo"},
        {"República Dominicana", "Dominican Republic"}, {"República de Gambia", "Gambia"}, {"República del Congo", "Republic of the Congo"}, {"Ruanda", "Rwanda"},
        {"Rumania", "Romania"}, {"Rusia", "Russia"}, {"Senegal", "Senegal"}, {"Serbia", "Serbia"},
        {"Sierra Leona", "Sierra Leone"}, {"Singapur", "Singapore"}, {"Siria", "Syria"}, {"Somalia", "Somalia"},
        {"Sri Lanka", "Sri Lanka"}, {"Suazilandia", "Eswatini"}, {"SudAfrica", "South Africa"}, {"Sudán", "Sudan"},
        {"Sudán del Sur", "South Sudan"}, {"Suecia", "Sweden"}, {"Suiza", "Switzerland"}, {"Surinam", "Suriname"},
        {"Sáhara Occidental", "Western Sahara"}, {"Tailandia", "Thailand"}, {"Taiwán", "Taiwan"}, {"Tanzania", "Tanzania"},
        {"Tayikistán", "Tajikistan"}, {"Togo", "Togo"}, {"Trinidad y Tobago", "Trinidad and Tobago"}, {"Turkmenistán", "Turkmenistan"},
        {"Turquía", "Turkey"}, {"Túnez", "Tunisia"}, {"Ucrania", "Ukraine"}, {"Uganda", "Uganda"},
        {"Uruguay", "Uruguay"}, {"Uzbekistán", "Uzbekistan"}, {"Venezuela", "Venezuela"}, {"Vietnam", "Vietnam"},
        {"Yemen", "Yemen"}, {"Yibuti", "Djibouti"}, {"Zambia", "Zambia"}, {"Zimbabue", "Zimbabwe"}
    }),
    MergedCountries = Table.NestedJoin(TrimmedText, {"Order Country"}, CountryNames, {"Spanish"}, "CountryLookup", JoinKind.LeftOuter),
    ExpandedCountries = Table.ExpandTableColumn(MergedCountries, "CountryLookup", {"English"}, {"Order Country EN"}),
    RemovedSpanishCountry = Table.RemoveColumns(ExpandedCountries, {"Order Country"}),

    // 7. Give columns clear, honest names.
    RenamedColumns = Table.RenameColumns(RemovedSpanishCountry, {
        {"Order Country EN", "Order Country"},
        {"order date (DateOrders)", "Order DateTime"}, {"shipping date (DateOrders)", "Ship DateTime"},
        {"Days for shipping (real)", "Days Real"}, {"Days for shipment (scheduled)", "Days Scheduled"},
        {"Late_delivery_risk", "Is Late"}, {"Sales", "Gross Sales"},
        {"Order Item Discount", "Discount Amount"}, {"Order Item Discount Rate", "Discount Rate"},
        {"Order Item Total", "Net Sales"}, {"Order Profit Per Order", "Item Profit"},
        {"Order Item Profit Ratio", "Profit Ratio"}, {"Order Item Product Price", "Unit Price"},
        {"Order Item Quantity", "Quantity"}, {"Product Card Id", "Product Id"}
    }),

    // 8. Add helper columns.
    AddedOrderDate = Table.AddColumn(RenamedColumns, "Order Date", each DateTime.Date([Order DateTime]), type date),
    AddedShipDate = Table.AddColumn(AddedOrderDate, "Ship Date", each DateTime.Date([Ship DateTime]), type date),
    AddedOrderYear = Table.AddColumn(AddedShipDate, "Order Year", each Date.Year([Order Date]), Int64.Type),
    AddedOrderMonth = Table.AddColumn(AddedOrderYear, "Order Month", each Date.StartOfMonth([Order Date]), type date),
    AddedDelay = Table.AddColumn(AddedOrderMonth, "Shipping Delay Days", each [Days Real] - [Days Scheduled], Int64.Type),
    AddedIsCanceled = Table.AddColumn(AddedDelay, "Is Canceled", each if [Delivery Status] = "Shipping canceled" then 1 else 0, Int64.Type),
    RemovedDateTimes = Table.RemoveColumns(AddedIsCanceled, {"Order DateTime", "Ship DateTime"}),

    // 9. Safety checks: drop rows with no Order Item Id, then keep one row per Order Item Id.
    RemovedBlankKeys = Table.SelectRows(RemovedDateTimes, each [Order Item Id] <> null),
    RemovedDuplicates = Table.Distinct(RemovedBlankKeys, {"Order Item Id"}),

    // 10. Put columns in a tidy order: IDs, dates, delivery, customer, product, geography, money.
    ReorderedColumns = Table.ReorderColumns(RemovedDuplicates, {
        "Order Item Id", "Order Id", "Order Date", "Ship Date", "Order Year", "Order Month",
        "Order Status", "Delivery Status", "Is Late", "Is Canceled", "Shipping Mode",
        "Days Real", "Days Scheduled", "Shipping Delay Days",
        "Customer Id", "Customer Segment",
        "Product Id", "Product Name", "Category Id", "Category Name", "Department Id", "Department Name",
        "Market", "Order Region", "Order Country", "Order State", "Order City",
        "Quantity", "Unit Price", "Gross Sales", "Discount Rate", "Discount Amount", "Net Sales",
        "Item Profit", "Profit Ratio"
    }),
    SortedRows = Table.Sort(ReorderedColumns, {{"Order Date", Order.Ascending}, {"Order Item Id", Order.Ascending}})
in
    SortedRows
