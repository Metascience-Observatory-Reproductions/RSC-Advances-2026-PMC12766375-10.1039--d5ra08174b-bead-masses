"""Consistency checks on Supplementary Table S2 that need no detection tool.

Reads table_s2_bead_masses.csv and prints numbered observations.
"""

import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
C1, C2, C3 = ("dry-bead weight [mg] (1)", "dry-bead weight [mg] (2)",
              "dry-bead weight [mg] (3)")

all_rows = list(csv.DictReader(open(HERE / "table_s2_bead_masses.csv", encoding="utf-8")))
rows = [r for r in all_rows if r["row"].isdigit()]
avg = next(r for r in all_rows if r["row"] == "Average")
std = next(r for r in all_rows if r["row"] == "STD")
col = {c: np.array([float(r[c]) for r in rows]) for c in (C1, C2, C3)}
N = len(rows)

print(f"1. Table S2 has {N} rows per column (Methods: \"Eighty-five wet beads\").")

print("2. Column summaries recomputed from the 85 printed values, against the table's own "
      "Average and STD rows:")
for c in (C1, C2, C3):
    v = col[c]
    print(f"   {c}: mean {v.mean():.4f}, SD (n) {v.std():.4f}, SD (n-1) {v.std(ddof=1):.4f}; "
          f"printed Average {avg[c]}, STD {std[c]}")

print("3. Text (Results): \"the average dry-bead weight was 52.71 \u00b1 2.32 mg\" equals column 1's "
      f"mean {col[C1].mean():.2f} and population SD {col[C1].std():.2f}; \"a dry weight of "
      f"2.19 \u00b1 0.12 mg\" equals column 2's mean {col[C2].mean():.2f} and SD {col[C2].std():.2f}; "
      f"\"swelled to an average weight of 28.76 mg\" differs from column 3's mean "
      f"{col[C3].mean():.2f} and from its printed Average 28.26.")


def standardised(seed, mean, sd):
    z = np.random.RandomState(seed).standard_normal(N)
    return mean + sd * (z - z.mean()) / z.std(), z


print("4. Rescaling the draws to exactly the reported mean and SD reproduces each column; a "
      "plain a + b*z map needs four-decimal constants:")
for c, seed, m, s in ((C1, 3, 52.71, 2.32), (C2, 5, 2.19, 0.12)):
    g, z = standardised(seed, m, s)
    n_std = int((np.round(g, 2) == col[c]).sum())
    g1, _ = standardised(seed, m, s * np.std(z) / np.std(z, ddof=1))  # sample-SD variant
    n_ddof1 = int((np.round(g1, 2) == col[c]).sum())
    b, a = np.polyfit(z, col[c], 1)
    print(f"   {c}: seed {seed}: (z - mean(z))/std(z, ddof=0) gives {n_std} of {N}; "
          f"ddof=1 gives {n_ddof1} of {N}; least-squares line a = {a:.4f}, b = {b:.4f} "
          f"(= {m} - {s}*mean(z)/std(z) = {m - s * z.mean() / z.std():.4f}, "
          f"{s}/std(z) = {s / z.std():.4f})")

print("5. Printed precision: every value has at most 2 decimals; trailing zeros are dropped "
      "(e.g. row 6 prints 52.1, row 9 col 2 prints 2.2):")
for c in (C1, C2, C3):
    texts = [r[c] for r in rows]
    short = sum(1 for t in texts if len(t.split(".")[-1]) < 2 or "." not in t)
    print(f"   {c}: {short} of {N} cells printed with fewer than 2 decimals")

print("6. Correlations between the 85-row columns (row-paired):")
m = np.corrcoef(np.vstack([col[C1], col[C2], col[C3]]))
print(f"   r(1,2) = {m[0, 1]:.3f}, r(1,3) = {m[0, 2]:.3f}, r(2,3) = {m[1, 2]:.3f}")

print("7. Column 3 against NumPy legacy streams (seeds 0-100000, standard normal draws "
      "starting at positions 0, 85 and 170, and uniform draws at 0): largest |r| found")
c3 = col[C3]
best = (0.0, None)
for seed in range(100001):
    rs = np.random.RandomState(seed)
    z = rs.standard_normal(255)
    for o in (0, 85, 170):
        r = abs(np.corrcoef(z[o:o + N], c3)[0, 1])
        if r > best[0]:
            best = (r, f"seed {seed}, normal draws {o}-{o + N - 1}")
    u = np.random.RandomState(seed).random_sample(N)
    r = abs(np.corrcoef(u, c3)[0, 1])
    if r > best[0]:
        best = (r, f"seed {seed}, uniform draws 0-{N - 1}")
print(f"   |r| = {best[0]:.3f} ({best[1]}); a generated column rescaled by a + b*z would give "
      f"|r| close to 1.")
