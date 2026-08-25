#!/usr/bin/env python3
import csv
import sys

for row in csv.reader(sys.stdin):
    if not row or row[0] == "id":
        continue
    try:
        _, _, categoria, valor = row
        print(f"{categoria}\t{float(valor):.2f}")
    except (ValueError, IndexError):
        continue
