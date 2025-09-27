#!/usr/bin/env python3
import sys
import csv

# Columns in your CSV (adjust indexes if needed)
COL_CONT  = 1   # continent
COL_LIFE  = 3   # life-expectancy
COL_HDI   = 4   # HDI
COL_GDP   = 5   # GDP per capita

reader = csv.reader(sys.stdin)
for row in reader:
    try:
        continent = row[COL_CONT].strip()
        life  = float(row[COL_LIFE])
        hdi   = float(row[COL_HDI])
        gdp   = float(row[COL_GDP])
    except (ValueError, IndexError):
        # skip malformed / header lines
        continue

    # Key  ➜  continent
    # Value ➜ comma-separated numeric fields
    print(f"{continent}\t{life},{hdi},{gdp}")
