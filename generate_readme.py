#!/usr/bin/env python3
"""Bangun tabel log di README.md dari data/yusup_log.csv."""
import csv
import pathlib

ROOT = pathlib.Path(__file__).parent
START, END = "<!-- LIBRARY:START -->", "<!-- LIBRARY:END -->"


def build_table(rows):
    if not rows:
        return "_Belum ada desain. Catat di `data/yusup_log.csv` setelah `/yusup-taste` dipakai._"
    head = "| ID | Brand | Canvas | Platform | Ide besar | Tuas berubah | Status |\n|---|---|---|---|---|---|---|"
    lines = [
        f"| {r['id']} | {r['brand']} | {r['canvas']} | {r['platform']} | {r['ide_besar']} | {r['tuas_berubah']} | {r['status']} |"
        for r in rows
    ]
    return "\n".join([head, *lines])


def main():
    with open(ROOT / "data" / "yusup_log.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if START not in readme or END not in readme:
        raise SystemExit("Penanda LIBRARY tidak ditemukan di README.md")
    before, rest = readme.split(START, 1)
    _, after = rest.split(END, 1)
    new = f"{before}{START}\n{build_table(rows)}\n{END}{after}"
    (ROOT / "README.md").write_text(new, encoding="utf-8")
    print(f"README diperbarui: {len(rows)} desain")


if __name__ == "__main__":
    main()
