#!/usr/bin/env python3
import sys

def parse_value(v):
    life, hdi, gdp = map(float, v.split(","))
    return life, hdi, gdp

header_printed = False
current_key = None
sum_life = sum_hdi = sum_gdp = cnt = 0

def emit(continent, life_sum, hdi_sum, gdp_sum, n):
    """Print one output line with header if needed."""
    global header_printed
    if not header_printed:
        # Header: 3 tab-separated metric names
        print("Continent\tmean_life_exp\tmean_HDI\tmean_GDP_per_capita")
        header_printed = True
    print(f"{continent}\t{life_sum/n:.2f}\t{hdi_sum/n:.4f}\t{gdp_sum/n:.2f}")

for line in sys.stdin:
    key, value = line.rstrip("\n").split("\t", 1)
    life, hdi, gdp = parse_value(value)

    if current_key is None:
        current_key = key

    if key != current_key:
        emit(current_key, sum_life, sum_hdi, sum_gdp, cnt)
        # reset
        current_key = key
        sum_life = sum_hdi = sum_gdp = cnt = 0

    sum_life += life
    sum_hdi  += hdi
    sum_gdp  += gdp
    cnt += 1

# flush last continent
if current_key is not None and cnt:
    emit(current_key, sum_life, sum_hdi, sum_gdp, cnt)

