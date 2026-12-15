"""
Loads "Spreadsheet Dataset.xlsx" into workshop.db (SQLite) so it can be browsed with Datasette.

Every sheet becomes a table with the same name and columns. Values are copied exactly as
they appear in the spreadsheet: no cleaning, no keys, no constraints. Spotting what's wrong
with the data is the point of the exercise, so please don't "fix" anything here.

Usage:  python scripts/build_db.py
"""
import sqlite3
from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parent.parent
XLSX = ROOT / "Spreadsheet Dataset.xlsx"
DB = ROOT / "workshop.db"


def sql_type(values):
    vals = [v for v in values if v is not None]
    if vals and all(isinstance(v, int) and not isinstance(v, bool) for v in vals):
        return "INTEGER"
    if vals and all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in vals):
        return "REAL"
    return "TEXT"


def main():
    if DB.exists():
        DB.unlink()
    wb = load_workbook(XLSX, read_only=True, data_only=True)
    con = sqlite3.connect(DB)
    for ws in wb.worksheets:
        rows = [r for r in ws.iter_rows(values_only=True) if any(v is not None for v in r)]
        header, body = [str(h) for h in rows[0]], rows[1:]
        types = [sql_type([r[i] for r in body]) for i in range(len(header))]
        cols = ", ".join(f'"{h}" {t}' for h, t in zip(header, types))
        con.execute(f'CREATE TABLE "{ws.title}" ({cols})')
        con.executemany(f'INSERT INTO "{ws.title}" VALUES ({", ".join("?" * len(header))})',
                        [tuple(r[: len(header)]) for r in body])
        print(f"  {ws.title}: {len(body)} rows")
    con.commit()
    con.close()
    print("Built", DB.name)


if __name__ == "__main__":
    main()
