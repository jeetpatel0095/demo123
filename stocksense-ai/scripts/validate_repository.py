"""Static checks only; Odoo model/view validation needs a running Odoo server."""
import ast
import csv
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
addons = ROOT / "addons"
for path in ROOT.rglob("*.py"):
    if ".venv" not in path.parts:
        ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
for path in addons.rglob("*.xml"):
    ET.parse(path)
for path in addons.glob("*/__manifest__.py"):
    data = ast.literal_eval(path.read_text())
    assert data["version"].startswith("19.0.")
    assert (path.parent / "__init__.py").is_file()
    for name in data["data"]:
        assert (path.parent / name).is_file(), name
    for dep in data["depends"]:
        if dep.startswith("stocksense_"):
            assert (addons / dep / "__manifest__.py").is_file(), dep
    for entries in data.get("assets", {}).values():
        for name in entries:
            assert (addons / name).is_file(), name
for path in addons.rglob("ir.model.access.csv"):
    rows = list(csv.reader(path.read_text().splitlines()))
    assert all(len(row) == 8 for row in rows), path
    assert len({row[0] for row in rows[1:]}) == len(rows) - 1, path
print("Static checks passed: Python syntax, XML parsing, manifests, asset paths, ACL CSV structure.")
