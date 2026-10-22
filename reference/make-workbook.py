# Builds images/ridgeline-coffee.xlsx, the workbook readers download, from reference/case-data/*.csv.
# Run after generate-case-data.mjs:  python reference/make-workbook.py   (needs openpyxl)
# Each data set is an Excel Table, because R for Excel turns a Table into an R data frame of the same name.
# SurveyRaw is deliberately left as a plain range with text quirks: chapter 3 cleans it and makes it a Table.
import csv, os, datetime
from openpyxl import Workbook
from openpyxl.styles import Font
from openpyxl.worksheet.table import Table, TableStyleInfo

here = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(here, "..", "images", "ridgeline-coffee.xlsx")
os.makedirs(os.path.dirname(out), exist_ok=True)

def typed(col, v, raw):
    if v == "":
        return None
    if col.endswith("date"):
        return datetime.datetime.strptime(v, "%Y-%m-%d")
    if raw:  # keep the raw sheet's text quirks ("$8.27", " Yes") exactly as they are
        try:
            return float(v) if "." in v else int(v)
        except ValueError:
            return v
    try:
        return float(v) if "." in v else int(v)
    except ValueError:
        return v

wb = Workbook()
about = wb.active
about.title = "About"
lines = [
    "Ridgeline Coffee Co. case data (fictional), for Introduction to Business Statistics in Microsoft Excel.",
    "",
    "Sheet / Table: what one row is",
    "Stores (Table Stores): a store",
    "DailySales (Table DailySales): one store on one day of 2025",
    "Survey (Table Survey): a customer survey response (cleaned)",
    "SurveyRaw (no Table yet): the same survey before cleaning, used in the data-preparation chapter",
    "Staff (Table Staff): an employee",
    "CouponTest (Table CouponTest): a loyalty customer in a randomized mobile-coupon test",
]
for i, t in enumerate(lines, 1):
    about.cell(i, 1, t)
about["A1"].font = Font(bold=True)
about.column_dimensions["A"].width = 100

sheets = [("stores.csv", "Stores", "Stores"), ("daily_sales.csv", "DailySales", "DailySales"), ("survey.csv", "Survey", "Survey"),
          ("survey_raw.csv", "SurveyRaw", None), ("staff.csv", "Staff", "Staff"), ("coupon_test.csv", "CouponTest", "CouponTest")]
for file, sheet, table in sheets:
    ws = wb.create_sheet(sheet)
    with open(os.path.join(here, "case-data", file), newline="", encoding="utf-8") as fh:
        rows = list(csv.reader(fh))
    header = rows[0]
    ws.append(header)
    for r in rows[1:]:
        ws.append([typed(c, v, table is None) for c, v in zip(header, r)])
    for j, c in enumerate(header, 1):
        letter = ws.cell(1, j).column_letter
        ws.column_dimensions[letter].width = max(10, len(c) + 3)
        if c.endswith("date"):
            for cell in ws[letter][1:]:
                cell.number_format = "yyyy-mm-dd"
    if table:
        ref = f"A1:{ws.cell(len(rows), len(header)).coordinate}"
        t = Table(displayName=table, ref=ref)
        t.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
        ws.add_table(t)
    else:
        for cell in ws[1]:
            cell.font = Font(bold=True)
    ws.freeze_panes = "A2"

wb.save(out)
print("wrote", os.path.normpath(out))
