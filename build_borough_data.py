"""Rebuild the borough delay figures from Serac Technologies exports.

The raw Serac files are licensed data and are NOT included in this package.
Usage:
    python build_borough_data.py serac_london_minor.csv serac_london_10-25.csv

Writes:
    borough-delays.csv      the figures in data/borough-delays.csv (months)
    boroughs-for-page.json  the same figures in days, in the format index.html uses
                            (paste each borough's one / multi / major into BOROUGHS)
"""
import json, sys
import numpy as np
import pandas as pd

FIX = {"Hammersmith & Fulham": "Hammersmith and Fulham", "Kensington & Chelsea": "Kensington and Chelsea",
       "Kingston": "Kingston upon Thames", "Royal Greenwich": "Greenwich"}
DPM = 30.4375  # days in an average month


def load(path):
    df = pd.read_csv(path, parse_dates=["validated_date", "decided_date"])
    df["days"] = (df.decided_date - df.validated_date).dt.days
    df["borough"] = df.borough.replace(FIX)
    return df[df.borough != "City of London"]


def stats(d, deadline):
    """n, share late, median overrun of late decisions, 90th-percentile decision time less deadline, longest wait (days)."""
    if len(d) == 0:
        return None
    late = d[d.days > deadline]
    over = late.days - deadline
    return {"n": int(len(d)), "late": round(len(late) / len(d), 4),
            "med": float(np.median(over)) if len(over) else 0.0,
            "p90": float(max(np.percentile(d.days, 90) - deadline, 0)), "max": int(d.days.max())}


minor, major = load(sys.argv[1]), load(sys.argv[2])
# Approved applications for new homes only (refusals and change of use left out)
minor = minor[(minor.application_type == "Full") & (minor.decision == "Granted")]
major = major[major.application_type.str.startswith("Full") & (major.decision == "Granted")]

page, rows = {}, []
for b in sorted(minor.borough.unique()):
    m, j = minor[minor.borough == b], major[major.borough == b]
    bands = {"one": stats(m[m.dwellings_proposed == 1], 56),     # 8-week deadline
             "multi": stats(m[m.dwellings_proposed >= 2], 56),
             "major": stats(j, 91)}                               # 13-week deadline (10+ homes)
    page[b] = bands
    for k, label in [("one", "1 home"), ("multi", "2-9 homes"), ("major", "10-25 homes")]:
        s = bands[k]
        if s:
            rows.append([b, label, s["n"], round(s["late"] * 100, 1), round(s["med"] / DPM, 1), round(s["p90"] / DPM, 1), s["max"]])

pd.DataFrame(rows, columns=["Borough", "Scheme size", "Approved decisions", "Decided late (%)",
                            "Average delay past deadline (median, months)", "Slowest tenth past deadline (months)",
                            "Longest wait for a decision (days)"]).to_csv("borough-delays.csv", index=False)
json.dump(page, open("boroughs-for-page.json", "w"), indent=1)
print(f"{len(page)} boroughs written")
