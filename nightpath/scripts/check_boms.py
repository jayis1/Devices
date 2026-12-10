import csv
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "hardware" / "bom"
required = {"ref", "qty", "manufacturer", "part_number", "description", "notes"}
files = sorted(root.glob("*-BOM.csv"))
assert len(files) == 3, f"expected 3 node BOMs, got {len(files)}"
for path in files:
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        assert set(reader.fieldnames or []) == required, f"bad columns: {path}"
        rows = list(reader)
    assert rows, f"empty BOM: {path}"
    assert all(r["ref"] and int(r["qty"]) > 0 and r["part_number"] for r in rows), path
print(f"validated {len(files)} BOMs")
