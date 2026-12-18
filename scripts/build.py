"""Build daily and monthly ship transits through 28 maritime chokepoints (IMF PortWatch).

archive/daily-chokepoints-raw.csv  all rows of the Daily_Chokepoints_Data layer,
    https://services9.arcgis.com/weJ1QsnbMYJlCHdG/arcgis/rest/services/Daily_Chokepoints_Data/FeatureServer/0
archive/chokepoints-raw.csv        the PortWatch_chokepoints_database layer (names, locations)

Writes data/daily.csv, data/monthly.csv and data/chokepoints.csv.
Run: python3 scripts/build.py
"""
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TYPES = [("container", "container"), ("dry_bulk", "dry_bulk"), ("general_cargo", "general_cargo"),
         ("roro", "roro"), ("tanker", "tanker"), ("cargo", "cargo"), ("total", "total")]


def read(name):
    with open(ROOT / "archive" / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write(name, header, rows):
    with open(ROOT / "data" / name, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def num(s):
    return int(s)


def main():
    raw = read("daily-chokepoints-raw.csv")
    daily = []
    for r in raw:
        cid = int(r["portid"].replace("chokepoint", ""))
        ships = [num(r[f"n_{t}"]) for t, _ in TYPES]
        tonnes = [num(r["capacity" if t == "total" else f"capacity_{t}"]) for t, _ in TYPES]
        # Totals are the sum of their parts in the source.
        assert ships[5] == sum(ships[:4]) and ships[6] == ships[5] + ships[4], r
        daily.append([r["date"], cid, r["portname"]] + ships + tonnes)
    daily.sort(key=lambda x: (x[0], x[1]))
    keys = {(d[0], d[1]) for d in daily}
    assert len(keys) == len(daily), "duplicate date and chokepoint"
    assert len(daily) >= 80000, len(daily)
    write("daily.csv", ["date", "chokepoint_id", "chokepoint"]
          + [f"{t}_ships" for _, t in TYPES] + [f"{t}_tonnes" for _, t in TYPES], daily)

    # Monthly: average per day over the days in the month.
    acc = defaultdict(lambda: [0, 0, 0, 0, 0])
    names = {}
    for d in daily:
        k = (d[0][:7], d[1])
        names[d[1]] = d[2]
        a = acc[k]
        a[0] += 1
        a[1] += d[3 + 6]       # total ships
        a[2] += d[3 + 4]       # tankers
        a[3] += d[3 + 5]       # cargo ships
        a[4] += d[10 + 6]      # total tonnes
    monthly = []
    for (m, cid), (n, ships, tank, cargo, tonnes) in sorted(acc.items()):
        monthly.append([m, cid, names[cid], n, f"{ships / n:.1f}", f"{tank / n:.1f}", f"{cargo / n:.1f}", round(tonnes / n)])
    write("monthly.csv", ["month", "chokepoint_id", "chokepoint", "days", "ships_per_day", "tankers_per_day",
                          "cargo_ships_per_day", "tonnes_per_day"], monthly)

    cps = []
    for r in read("chokepoints-raw.csv"):
        cid = int(r["portid"].replace("chokepoint", ""))
        cps.append([cid, r["portname"], f"{float(r['lat']):.4f}", f"{float(r['lon']):.4f}", r["vessel_count_total"],
                    r["industry_top1"], r["industry_top2"], r["industry_top3"]])
    cps.sort()
    assert [c[0] for c in cps] == sorted(names), "chokepoint lists differ"
    write("chokepoints.csv", ["chokepoint_id", "chokepoint", "lat", "lon", "ships_per_year_2019_2024",
                              "top_industry_1", "top_industry_2", "top_industry_3"], cps)
    print(f"{len(daily)} daily rows ({daily[0][0]} to {daily[-1][0]}), {len(monthly)} monthly rows, {len(cps)} chokepoints")


if __name__ == "__main__":
    main()
