#!/usr/bin/env python3
"""Validasi file NDJSON objek PDRD terhadap skema modul.

Pemakaian:
    python3 validator/validasi.py <skema-modul.json> <file.ndjson>

Butuh paket `jsonschema` (>= 4.18) dan `referencing`.
"""
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

AKAR = Path(__file__).resolve().parent.parent
SKEMA_DIR = AKAR / "schema"


def muat_registry() -> Registry:
    resources = []
    for p in SKEMA_DIR.rglob("*.schema.json"):
        s = json.loads(p.read_text(encoding="utf-8"))
        resources.append((s["$id"], Resource.from_contents(s)))
    return Registry().with_resources(resources)


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    skema = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    validator = Draft202012Validator(skema, registry=muat_registry(), format_checker=FormatChecker())
    jumlah_galat = 0
    with open(sys.argv[2], encoding="utf-8") as f:
        for no, baris in enumerate(f, start=1):
            if not baris.strip():
                continue
            try:
                record = json.loads(baris)
            except json.JSONDecodeError as e:
                print(f"baris {no}: JSON tidak valid: {e}")
                jumlah_galat += 1
                continue
            for g in sorted(validator.iter_errors(record), key=lambda e: list(e.absolute_path)):
                lokasi = "/".join(str(x) for x in g.absolute_path) or "(akar)"
                print(f"baris {no}: {lokasi}: {g.message}")
                jumlah_galat += 1
    if jumlah_galat:
        print(f"GAGAL: {jumlah_galat} galat")
        return 1
    print("LULUS: semua record valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
