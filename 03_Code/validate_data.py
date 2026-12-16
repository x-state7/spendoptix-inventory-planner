
from pathlib import Path
import pandas as pd
import sys

ROOT = Path(__file__).resolve().parents[1]

FILES = {
    "raw": ROOT / "01_Data/raw_inventory.csv",
    "clean": ROOT / "01_Data/clean_inventory.csv",
    "candidates": ROOT / "03_Code/product_prototype/candidates.csv",
    "excluded": ROOT / "03_Code/product_prototype/excluded.csv",
    "workbook": ROOT / "01_Data/data_quality_audit.xlsx",
    "audience": ROOT / "01_Data/audience_audit/audience_audit.csv",
}

errors = []

def check(condition, message):
    if condition:
        print("[PASS]", message)
    else:
        print("[FAIL]", message)
        errors.append(message)

# Check files exist
for name, path in FILES.items():
    check(path.exists(), f"{name} file exists")

if errors:
    print("\nMissing files detected. Fix these before continuing.")
    sys.exit(1)

# Read CSV files
raw = pd.read_csv(FILES["raw"])
clean = pd.read_csv(FILES["clean"])
candidates = pd.read_csv(FILES["candidates"])
excluded = pd.read_csv(FILES["excluded"])
audience = pd.read_csv(FILES["audience"])

# Check raw and clean inventory
check(len(raw) == 16, "Raw inventory contains 16 records")
check(len(clean) == 16, "Clean inventory contains 16 records")
check(raw["row"].nunique() == 16, "Raw inventory has 16 unique row IDs")
check(clean["source_row"].nunique() == 16, "Clean inventory has 16 unique source row IDs")

# Check candidate and excluded records
check(len(candidates) == 6, "Six preliminary candidates are present")
check(len(excluded) == 10, "Ten excluded records are present")

candidate_rows = set(candidates["source_row"].astype(int))
excluded_rows = set(excluded["source_row"].astype(int))

check(
    candidate_rows.isdisjoint(excluded_rows),
    "No source row appears in both candidates and exclusions"
)

all_rows = candidate_rows | excluded_rows

check(
    all_rows == set(range(1, 17)),
    "All 16 source rows are accounted for"
)

# Check floor constraint
floors = pd.to_numeric(candidates["floor_cpm_inr"], errors="coerce")

check(
    floors.notna().all() and (floors < 100).all(),
    "All shortlisted floors are below ₹100 CPM"
)

# Check workbook sheets
workbook = pd.ExcelFile(FILES["workbook"])
required_sheets = {
    "Original_Data",
    "Audit",
    "Top_5_Risks",
    "Source_Register",
}

check(
    required_sheets.issubset(set(workbook.sheet_names)),
    "Audit workbook contains all four expected sheets"
)

# Check audience audit
check(
    {"dimension", "segment", "percentage", "total_percentage",
     "status", "issue"}.issubset(set(audience.columns)),
    "Audience audit contains expected columns"
)

income = audience[audience["dimension"] == "Income"]
income_total = income["percentage"].sum()

check(
    income_total == 101,
    "Original income percentages retain their 101% total"
)

print("\n--------------------------------")
if errors:
    print(f"VALIDATION FAILED: {len(errors)} issue(s)")
    sys.exit(1)
else:
    print("ALL STRUCTURAL CHECKS PASSED")
    print("--------------------------------")
