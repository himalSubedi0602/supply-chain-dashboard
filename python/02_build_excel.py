"""
Phase 2: build the Excel workbook skeleton from data/sample_5000.csv.

What it makes (excel/supply_chain_analysis.xlsx):
  - How To Use : short guide to the workbook
  - Data       : 5,000 sample rows as an Excel Table, plus helper columns written as
                 real Excel formulas (Is Late, Shipping Delay Days, Order Month, XLOOKUP ...)
  - Targets    : lookup table, Order Region -> Target On-Time %
  - Findings   : empty space for 3 observations (written by Himal)

PivotTables and charts are NOT made here: they are built by hand in Excel.

WARNING: running this again OVERWRITES excel/supply_chain_analysis.xlsx and erases the
hand-built PivotTables, charts and Findings. It will not run if the file already exists.

Run from the project folder:
    .venv/bin/python python/02_build_excel.py
"""
from pathlib import Path

import pandas as pd
from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

ROOT = Path(__file__).resolve().parent.parent
SAMPLE = ROOT / "data" / "sample_5000.csv"
OUT = ROOT / "excel" / "supply_chain_analysis.xlsx"

ON_TIME_TARGET = 0.90  # company target from PLAN.md (same for every region; change in the Targets sheet)
TREND_END = "2017-09-30"  # decision from Phase 1: data after Sep 2017 is incomplete

if OUT.exists():
    raise SystemExit(f"{OUT.name} already exists. Move or rename it first; this script would erase the hand-built pivots.")

BOLD = Font(bold=True)
HEADER_FILL = PatternFill("solid", fgColor="1F4E78")
HEADER_FONT = Font(bold=True, color="FFFFFF")
RED_FILL = PatternFill("solid", fgColor="FFC7CE")
RED_FONT = Font(color="9C0006")
ORANGE_FILL = PatternFill("solid", fgColor="FFD8A8")
ORANGE_FONT = Font(color="8A4B00")

# ---------------------------------------------------------------- load sample
df = pd.read_csv(SAMPLE)
df["Order Date"] = pd.to_datetime(df["order date (DateOrders)"], format="%m/%d/%Y %H:%M").dt.normalize()
df["Ship Date"] = pd.to_datetime(df["shipping date (DateOrders)"], format="%m/%d/%Y %H:%M").dt.normalize()
df = df.sort_values(["Order Date", "Order Id", "Order Item Id"]).reset_index(drop=True)

# Data sheet layout: (header, source column or None, Excel formula template or None, number format)
# In formulas, {r} is replaced by the row number.
COLUMNS = [
    ("Order Id", "Order Id", None, "0"),
    ("Order Item Id", "Order Item Id", None, "0"),
    ("Order Date", "Order Date", None, "yyyy-mm-dd"),
    ("Ship Date", "Ship Date", None, "yyyy-mm-dd"),
    ("Order Month", None, "=DATE(YEAR(C{r}),MONTH(C{r}),1)", "yyyy-mm"),
    ("Order Year", None, "=YEAR(C{r})", "0"),
    ("In Trend Window", None, f'=IF(C{{r}}<=DATE({TREND_END[:4]},{int(TREND_END[5:7])},{int(TREND_END[8:])}),"Yes","No")', None),
    ("Shipping Mode", "Shipping Mode", None, None),
    ("Delivery Status", "Delivery Status", None, None),
    ("Order Status", "Order Status", None, None),
    ("Is Canceled", None, '=IF(I{r}="Shipping canceled","Yes","No")', None),
    ("Days Real", "Days for shipping (real)", None, "0"),
    ("Days Scheduled", "Days for shipment (scheduled)", None, "0"),
    ("Shipping Delay Days", None, "=L{r}-M{r}", "0"),
    ("Is Late", None, '=IF(I{r}="Late delivery",1,0)', "0"),
    ("Market", "Market", None, None),
    ("Order Region", "Order Region", None, None),
    ("Order Country", "Order Country", None, None),
    ("Customer Segment", "Customer Segment", None, None),
    ("Department Name", "Department Name", None, None),
    ("Category Name", "Category Name", None, None),
    ("Product Name", "Product Name", None, None),
    ("Quantity", "Order Item Quantity", None, "0"),
    ("Gross Sales", "Sales", None, "$#,##0.00"),
    ("Discount Rate", "Order Item Discount Rate", None, "0%"),
    ("Net Sales", "Order Item Total", None, "$#,##0.00"),
    ("Item Profit", "Order Profit Per Order", None, "$#,##0.00"),
    # XLOOKUP: find this row's region in the Targets sheet and return its target.
    # TRIM removes the double space in "South of  USA". _xlfn. tells Excel it is a modern function.
    ("Target On-Time %", None,
     '=_xlfn.XLOOKUP(TRIM(Q{r}),Targets!$A$2:$A$30,Targets!$B$2:$B$30,"Not found")', "0%"),
]
COL = {name: get_column_letter(i + 1) for i, (name, *_) in enumerate(COLUMNS)}
assert COL["Order Date"] == "C" and COL["Delivery Status"] == "I" and COL["Order Region"] == "Q"
assert COL["Days Real"] == "L" and COL["Days Scheduled"] == "M" and COL["Is Late"] == "O"

wb = Workbook()

# ---------------------------------------------------------------- How To Use
guide = wb.active
guide.title = "How To Use"
lines = [
    ("Supply Chain Analysis: Excel workbook (Phase 2)", True),
    ("", False),
    ("Data: 5,000 random rows from the DataCo dataset (data/sample_5000.csv, seed 42).", False),
    ("Built by python/02_build_excel.py. PivotTables, charts and Findings are made by hand.", False),
    ("", False),
    ("Sheets", True),
    ("Data: one row = one item in an order. Grey header = original data, green header = formula column.", False),
    ("Targets: lookup table, Order Region -> Target On-Time %. Used by XLOOKUP in the Data sheet.", False),
    ("Findings: write 3 observations from your PivotTables here.", False),
    ("", False),
    ("Rules we decided in Phase 1", True),
    ("1. Late rate: filter Is Canceled = No (canceled shipments were never delivered).", False),
    ("2. Trends over time: filter In Trend Window = Yes (data after Sep 2017 is incomplete).", False),
    ("3. Profit margin: Item Profit / Net Sales (sales after discount).", False),
    ("", False),
    ("Colors", True),
    ("Red Delivery Status = late delivery.  Orange Item Profit = loss (negative profit).", False),
]
for i, (text, bold) in enumerate(lines, start=1):
    cell = guide.cell(row=i, column=1, value=text)
    if bold:
        cell.font = Font(bold=True, size=14 if i == 1 else 12)
guide.column_dimensions["A"].width = 100

# ---------------------------------------------------------------- Data
ws = wb.create_sheet("Data")
FORMULA_HEADER_FILL = PatternFill("solid", fgColor="2E7D32")
RAW_HEADER_FILL = PatternFill("solid", fgColor="595959")

for c, (header, source, formula, _) in enumerate(COLUMNS, start=1):
    cell = ws.cell(row=1, column=c, value=header)
    cell.font = HEADER_FONT
    cell.fill = FORMULA_HEADER_FILL if formula else RAW_HEADER_FILL
    cell.alignment = Alignment(wrap_text=True, vertical="center")

n = len(df)
for i in range(n):
    r = i + 2
    row = df.iloc[i]
    for c, (header, source, formula, fmt) in enumerate(COLUMNS, start=1):
        if formula:
            value = formula.format(r=r)
        else:
            value = row[source]
            if isinstance(value, pd.Timestamp):
                value = value.to_pydatetime()
            elif hasattr(value, "item"):
                value = value.item()  # numpy number -> plain Python number
        cell = ws.cell(row=r, column=c, value=value)
        if fmt:
            cell.number_format = fmt

last_row = n + 1
last_col = get_column_letter(len(COLUMNS))
table = Table(displayName="OrdersSample", ref=f"A1:{last_col}{last_row}")
table.tableStyleInfo = TableStyleInfo(name="TableStyleLight1", showRowStripes=True)
ws.add_table(table)
ws.freeze_panes = "C2"
ws.row_dimensions[1].height = 32
for c, (header, *_) in enumerate(COLUMNS, start=1):
    ws.column_dimensions[get_column_letter(c)].width = max(11, min(30, len(header) + 3))
ws.column_dimensions[COL["Product Name"]].width = 40

# Conditional formatting: late deliveries red, losses orange
status = COL["Delivery Status"]
ws.conditional_formatting.add(
    f"{status}2:{status}{last_row}",
    FormulaRule(formula=[f'${COL["Is Late"]}2=1'], fill=RED_FILL, font=RED_FONT),
)
profit = COL["Item Profit"]
ws.conditional_formatting.add(
    f"{profit}2:{profit}{last_row}",
    CellIsRule(operator="lessThan", formula=["0"], fill=ORANGE_FILL, font=ORANGE_FONT),
)

# ---------------------------------------------------------------- Targets
tg = wb.create_sheet("Targets")
regions = sorted({" ".join(r.split()) for r in pd.read_csv(SAMPLE, usecols=["Order Region"])["Order Region"]})
tg.append(["Order Region", "Target On-Time %"])
for region in regions:
    tg.append([region, ON_TIME_TARGET])
for cell in tg[1]:
    cell.font = HEADER_FONT
    cell.fill = HEADER_FILL
for row in tg.iter_rows(min_row=2, min_col=2, max_col=2):
    row[0].number_format = "0%"
tg_table = Table(displayName="RegionTargets", ref=f"A1:B{len(regions) + 1}")
tg_table.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
tg.add_table(tg_table)
tg.column_dimensions["A"].width = 22
tg.column_dimensions["B"].width = 18
tg["D1"] = "Note"
tg["D1"].font = BOLD
tg["D2"] = "90% is the company on-time target from PLAN.md (an assumption, the same for every region)."
tg["D3"] = "Change a number here and the Target On-Time % column in the Data sheet updates."

# ---------------------------------------------------------------- Findings
fd = wb.create_sheet("Findings")
fd["A1"] = "Findings from the Excel sample (5,000 rows)"
fd["A1"].font = Font(bold=True, size=14)
fd["A2"] = "Format: what I saw + the number + what it might mean. Numbers come from the PivotTables."
for i in range(3):
    fd.cell(row=4 + i * 2, column=1, value=f"{i + 1}.").font = BOLD
fd.column_dimensions["A"].width = 4
fd.column_dimensions["B"].width = 110

# Make Excel calculate every formula when the file is opened
wb.calculation.fullCalcOnLoad = True

OUT.parent.mkdir(exist_ok=True)
wb.save(OUT)
print(f"Saved {OUT.relative_to(ROOT)}  ({n:,} rows, {len(COLUMNS)} columns, {len(regions)} regions)")
