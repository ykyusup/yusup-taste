#!/usr/bin/env python3
"""Validasi data/yusup_log.csv terhadap config.yaml. Keluar dengan kode 1 jika ada error."""
import csv
import pathlib
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
REQUIRED = ["id", "brand", "canvas", "platform", "ide_besar", "tuas_berubah", "tool", "status"]


def validate(csv_path=None, config_path=None):
    cfg = yaml.safe_load((config_path or ROOT / "config.yaml").read_text(encoding="utf-8"))
    errors, seen_ids = [], set()
    with open(csv_path or ROOT / "data" / "yusup_log.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing_cols = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
        if missing_cols:
            return [f"kolom hilang: {missing_cols}"]
        for n, r in enumerate(reader, start=2):
            tag = f"baris {n}"
            for c in REQUIRED:
                if not (r[c] or "").strip():
                    errors.append(f"{tag}: kolom '{c}' kosong")
            if r["id"] in seen_ids:
                errors.append(f"{tag}: id duplikat '{r['id']}'")
            seen_ids.add(r["id"])
            levers = [x.strip() for x in (r["tuas_berubah"] or "").split("|") if x.strip()]
            unknown = [x for x in levers if x not in cfg["levers"]]
            if unknown:
                errors.append(f"{tag}: tuas tidak dikenal {unknown}")
            if len(set(levers)) < cfg["redesign"]["min_levers"]:
                errors.append(f"{tag}: tuas berubah kurang dari {cfg['redesign']['min_levers']}")
            if r["status"] and r["status"] not in cfg["statuses"]:
                errors.append(f"{tag}: status '{r['status']}' tidak dikenal")
    return errors


if __name__ == "__main__":
    errs = validate()
    for e in errs:
        print("ERROR:", e)
    sys.exit(1 if errs else 0)
