"""Regenerate the first two columns of Supplementary Table S2 ("Mass of TOCNB") with NumPy.

Column 1: np.random.seed(3), 85 standard normal draws, rescaled to mean 52.71 and
          (population) SD 2.32, rounded to 2 decimals.
Column 2: np.random.seed(5), 85 standard normal draws, rescaled to mean 2.19 and
          (population) SD 0.12, rounded to 2 decimals.

Reads table_s2_bead_masses.csv (the transcribed table), writes compare.csv, and exits
non-zero unless every one of the 170 cells equals the generated value rounded to 2 decimals.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 85

COLUMNS = [
    # (column name in Table S2, seed, target mean, target SD)
    ("dry-bead weight [mg] (1)", 3, 52.71, 2.32),
    ("dry-bead weight [mg] (2)", 5, 2.19, 0.12),
]


def generate(seed, mean, sd):
    np.random.seed(seed)
    z = np.random.standard_normal(N)
    return mean + sd * (z - z.mean()) / z.std()   # z.std() is the population SD (ddof=0)


rows = [r for r in csv.DictReader(open(HERE / "table_s2_bead_masses.csv", encoding="utf-8"))
        if r["row"].isdigit()]
assert len(rows) == N

gen = {name: generate(seed, m, s) for name, seed, m, s in COLUMNS}

out = []
n_ok = n_all = 0
per_col = {}
for i, r in enumerate(rows):
    rec = {"row": r["row"], "page": r["page"]}
    for k, (name, seed, m, s) in enumerate(COLUMNS, 1):
        pub = float(r[name])
        g = float(gen[name][i])
        d = pub - g
        rec[f"col{k}_published"] = r[name]
        rec[f"col{k}_generated"] = repr(g)
        rec[f"col{k}_diff"] = "0" if d == 0 else f"{d:.2e}"
        ok = round(g, 2) == pub
        n_all += 1
        n_ok += ok
        per_col.setdefault(name, [0, 0])
        per_col[name][0] += ok
        per_col[name][1] += 1
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]))
    w.writeheader()
    w.writerows(out)

for name, seed, m, s in COLUMNS:
    ok, tot = per_col[name]
    print(f"Table S2 {name}: seed {seed}, {m} + {s} * standardised z: {ok} of {tot} cells reproduced")
print(f"{n_ok} of {n_all} published Table S2 cells reproduced at the printed precision (2 decimals).")
sys.exit(0 if n_ok == n_all else 1)
