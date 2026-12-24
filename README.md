# Reproducing data in "Ammonium “catch and release” from wastewater using TEMPO-oxidized cellulose nanofiber beads" with a random number generator

**Summary**

- All 170 values in the first two columns of Supplementary Table S2 ("Mass of TOCNB", 85 beads, SI pages 3–5) are reproduced exactly at their printed two decimals.
- Recipe: NumPy `np.random.seed(3)` (column 1) and `np.random.seed(5)` (column 2), 85 standard normal draws each, rescaled to have exactly the mean and population SD printed under the table (52.71 ± 2.32 and 2.19 ± 0.12), then rounded to 2 decimals.
- The paper presents the 85 values as weighed beads: "Eighty-five wet beads were weighed and photographed" (Materials characterization). The Results quote the two columns' summaries as "the average dry-bead weight was 52.71 ± 2.32 mg" and "a dry weight of 2.19 ± 0.12 mg". No sentence says the values were simulated.
- The third column of Table S2 is not reproduced by any generator we tried. Its printed Average (28.26) and STD ("2,47") do not equal its own 85 values (mean 28.44, population SD 2.35).

## Paper

Yusleny Ramirez-Tarazona, Luz Amelia Calderón-Vergara, Cristian Blanco-Tirado, Marianny Y. Combariza. "Ammonium “catch and release” from wastewater using TEMPO-oxidized cellulose nanofiber beads". *RSC Advances* 16(1):155–170 (2026). DOI [10.1039/d5ra08174b](https://doi.org/10.1039/d5ra08174b); Europe PMC [PMC12766375](https://europepmc.org/article/PMC/PMC12766375).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article at <https://doi.org/10.1039/d5ra08174b> (or <https://europepmc.org/article/PMC/PMC12766375>) and download its Supplementary Information PDF (`RA-016-D5RA08174B-s001.pdf` in PMC). Table S2, "Mass of TOCNB", runs over SI pages 3–5: rows 1–24 on page 3, rows 25–66 on page 4, rows 67–85 and the Average and STD rows on page 5. The table has three columns, each headed "dry-bead weight [mg]"; the matched values are the first two columns, all 85 rows. `table_s2_bead_masses.csv` in this repository is a transcription of the whole table (all three columns plus the Average and STD rows), so you can check it against the PDF.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/RSC-Advances-2026-PMC12766375-10.1039--d5ra08174b-bead-masses.git
   cd RSC-Advances-2026-PMC12766375-10.1039--d5ra08174b-bead-masses
   ```
3. **Install.** Python 3, then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (`np.random.seed`), whose stream has not changed between NumPy versions.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Table S2 dry-bead weight [mg] (1): seed 3, 52.71 + 2.32 * standardised z: 85 of 85 cells reproduced
   Table S2 dry-bead weight [mg] (2): seed 5, 2.19 + 0.12 * standardised z: 85 of 85 cells reproduced
   170 of 170 published Table S2 cells reproduced at the printed precision (2 decimals).
   ```
   Success is the last line `170 of 170 ...` and exit status 0. The script writes `compare.csv` with the published value, the exact generated value and their difference for every cell.
5. **Check it by hand, without this repository's code.** Paste into a Python session:
   ```python
   import numpy as np
   np.random.seed(3)
   z = np.random.standard_normal(85)
   print(np.round(52.71 + 2.32 * (z - z.mean()) / z.std(), 2)[:5])
   np.random.seed(5)
   z = np.random.standard_normal(85)
   print(np.round(2.19 + 0.12 * (z - z.mean()) / z.std(), 2)[:5])
   ```
   Output:
   ```
   [56.82 53.84 53.09 48.78 52.27]
   [2.23 2.13 2.48 2.14 2.19]
   ```
   These are Table S2 rows 1–5 (SI page 3): column 1 prints 56.82, 53.84, 53.09, 48.78, 52.27 and column 2 prints 2.23, 2.13, 2.48, 2.14, 2.19.

## Table

Supplementary Table S2 is captioned only "Table S2. Mass of TOCNB." Each of its three columns is headed "dry-bead weight [mg]", and it ends with rows "Average 52.71 2.19 28.26" and "STD 2.32 0.12 2,47".

What the article says about the measurement:

- Materials characterization: "Eighty-five wet beads were weighed and photographed. The beads were then dried at room temperature for 24 hours until constant weight."
- Results and discussion (TOCN and TOCN beads (TOCNB) characterization): "Additionally, the average dry-bead weight was 52.71 ± 2.32 mg."
- Same section, a paragraph later: "The solid TOCN beads exhibited an average diameter of 2.19 ± 0.18 mm and a dry weight of 2.19 ± 0.12 mg" and "Upon immersion in distilled water, they swelled to an average weight of 28.76 mg".
- Data availability: "Supplementary information: TOCNBs characterization (oxidation degree and carboxylate content calculated from conductimetric titrations, along with IR-ATR spectra, zeta potential data, and bead mass)."

A search of the article for "simulat", "random", "synthetic", "seed", "hypothetical", "illustrat" and "example" finds no sentence about simulated or generated values: "synthetic" refers to synthetic wastewater and resins, "seed" to bean seeds, "illustrat" to a schematic and to Adobe Illustrator.

## Finding

```python
import numpy as np

N_BEADS = 85

# Table S2, column 1 (printed mean 52.71, STD 2.32)
np.random.seed(3)
z = np.random.standard_normal(N_BEADS)
z = (z - z.mean()) / z.std()            # rescale draws to mean 0, SD 1 exactly
column_1 = np.round(52.71 + 2.32 * z, 2)

# Table S2, column 2 (printed mean 2.19, STD 0.12)
np.random.seed(5)
z = np.random.standard_normal(N_BEADS)
z = (z - z.mean()) / z.std()
column_2 = np.round(2.19 + 0.12 * z, 2)

for row in range(N_BEADS):
    print(column_1[row], column_2[row])
```

- **Distribution.** Each column is 85 normal draws, standardised to sample mean 0 and population SD 1 (`std` with `ddof=0`, NumPy's default), then scaled to the mean and SD printed in the table's Average and STD rows. With the sample SD (`ddof=1`) only 23 and 79 of 85 cells reproduce (`checks.py`, observation 4).
- **Stream positions.** Draws 0–84 of each seed, in table order: row 1 is draw 0, row 85 is draw 84. Column 1 uses seed 3 and column 2 uses seed 5; each column starts at a fresh seed.
- **Rounding.** Two decimals, with trailing zeros dropped as printed (52.1 for 52.10; `checks.py`, observation 5).
- **Derived values.** The Average and STD rows of columns 1 and 2 are the targets of the rescaling, so they equal the columns' own mean and population SD; the text repeats them as "52.71 ± 2.32 mg" and "2.19 ± 0.12 mg".
- The article does not say the values were simulated.
- To run and check the program, see "How to reproduce".

## Published vs generated values

First and last rows of each SI page; all 170 cells are in `compare.csv`.

<table>
<tr><th rowspan="2">row</th><th rowspan="2">SI page</th><th colspan="3">dry-bead weight [mg] (1), seed 3</th><th colspan="3">dry-bead weight [mg] (2), seed 5</th></tr>
<tr><th>published</th><th>generated, rounded</th><th>generated</th><th>published</th><th>generated, rounded</th><th>generated</th></tr>
<tr><td>1</td><td>3</td><td>56.82</td><td>56.82</td><td>56.818635</td><td>2.23</td><td>2.23</td><td>2.229611</td></tr>
<tr><td>2</td><td>3</td><td>53.84</td><td>53.84</td><td>53.840770</td><td>2.13</td><td>2.13</td><td>2.133835</td></tr>
<tr><td>3</td><td>3</td><td>53.09</td><td>53.09</td><td>53.091936</td><td>2.48</td><td>2.48</td><td>2.476406</td></tr>
<tr><td>22</td><td>3</td><td>52.43</td><td>52.43</td><td>52.426496</td><td>2.07</td><td>2.07</td><td>2.068589</td></tr>
<tr><td>23</td><td>3</td><td>56.15</td><td>56.15</td><td>56.152462</td><td>2.07</td><td>2.07</td><td>2.066725</td></tr>
<tr><td>24</td><td>3</td><td>53.4</td><td>53.40</td><td>53.400750</td><td>2.12</td><td>2.12</td><td>2.122468</td></tr>
<tr><td>25</td><td>4</td><td>50.62</td><td>50.62</td><td>50.624659</td><td>2.3</td><td>2.30</td><td>2.298483</td></tr>
<tr><td>26</td><td>4</td><td>51.31</td><td>51.31</td><td>51.309138</td><td>2.26</td><td>2.26</td><td>2.263252</td></tr>
<tr><td>65</td><td>4</td><td>51.39</td><td>51.39</td><td>51.393413</td><td>2.25</td><td>2.25</td><td>2.245353</td></tr>
<tr><td>66</td><td>4</td><td>53.21</td><td>53.21</td><td>53.211127</td><td>2.18</td><td>2.18</td><td>2.176461</td></tr>
<tr><td>67</td><td>5</td><td>53.22</td><td>53.22</td><td>53.216256</td><td>2.32</td><td>2.32</td><td>2.322377</td></tr>
<tr><td>68</td><td>5</td><td>50.54</td><td>50.54</td><td>50.535661</td><td>2.17</td><td>2.17</td><td>2.165749</td></tr>
<tr><td>83</td><td>5</td><td>54.23</td><td>54.23</td><td>54.231838</td><td>2.27</td><td>2.27</td><td>2.267383</td></tr>
<tr><td>84</td><td>5</td><td>51.03</td><td>51.03</td><td>51.034020</td><td>2.27</td><td>2.27</td><td>2.271251</td></tr>
<tr><td>85</td><td>5</td><td>53.2</td><td>53.20</td><td>53.198896</td><td>2.3</td><td>2.30</td><td>2.301210</td></tr>
</table>

## Blocks by seed

Two seeds of NumPy's legacy Mersenne Twister, one per column.

| seed | generator | blocks | cells | draws used | where |
|---|---|---|---|---|---|
| 3 | NumPy legacy `standard_normal` | 1 | 85 | 0–84 | Table S2 column 1, rows 1–85 (SI pages 3–5) |
| 5 | NumPy legacy `standard_normal` | 1 | 85 | 0–84 | Table S2 column 2, rows 1–85 (SI pages 3–5) |
| **total** | | **2** | **170** | | |

The screen split each column into blocks at the SI page breaks (24, 42 and 19 rows) and fitted separate constants per page. With the rescaling above, one unbroken run of draws 0–84 per seed reproduces each whole column. The kit's blocks F1B2, F3B2 and F5B2 (in "Generator details" below) are sub-runs of column 1 that repeat rows already covered by F1B1, F3B1 and F5B1, so the kit's 219 claimed values count some cells twice; its per-block constants (such as 52.879 + 2.202·z) are close approximations of the rescaling 52.71 + 2.32·(z − mean)/SD, which `replay.py` uses for all 170 cells.

## Supporting observations

`python checks.py` prints these, numbered as here:

1. Table S2 has 85 rows per column, matching "Eighty-five wet beads" in the Methods.
2. Recomputed from the 85 printed values: column 1 mean 52.7096, SD 2.3200 (population) / 2.3338 (sample); column 2 mean 2.1902, SD 0.1206 / 0.1213. These equal the printed Average and STD rows (52.71, 2.32; 2.19, 0.12) when the STD is the population SD. Column 3: mean 28.4353, SD 2.3535 / 2.3675, against a printed Average of 28.26 and STD of "2,47".
3. The Results' "52.71 ± 2.32 mg" (called the "average dry-bead weight") and "2.19 ± 0.12 mg" (called "a dry weight") are column 1's and column 2's mean and population SD. The Results' swollen weight "28.76 mg" equals neither column 3's mean (28.44) nor its printed Average (28.26).
4. The rescaled draws reproduce 85 of 85 cells in each column. The least-squares line through the published values against the draws (a = 52.8791, b = 2.2024 for column 1; a = 2.1750, b = 0.1246 for column 2) agrees with the constants the rescaling implies (52.8794 and 2.2024; 2.1749 and 0.1240).
5. Trailing zeros are dropped: 10, 12 and 5 of the 85 cells in columns 1, 2 and 3 are printed with fewer than two decimals.
6. Row-paired correlations between the columns are small: r(1,2) = −0.192, r(1,3) = 0.058, r(2,3) = −0.220.
7. Column 3 against NumPy legacy streams, seeds 0–100,000 (normal draws starting at 0, 85 and 170; uniform draws at 0): the largest |r| is 0.512. A column made as a + b·z from one of these streams would give |r| close to 1.

## Figure comparison

Table S2's bead masses are plotted in no figure: Fig. 2a shows the distribution of bead axes, not masses, and Fig. 2b–c are photographs. So there is no overlay.

## Not explained

- **Column 3 of Table S2** (85 values, mean 28.44). Not reproduced: the screen of the whole SI found no match for it, a separate CPU screen of the column on its own (default matchers, without `--deep`; `screen/out_column3/`) found none, and `checks.py` observation 7 found no NumPy legacy seed up to 100,000 whose draws correlate with it. Its printed Average (28.26) and STD ("2,47", with a decimal comma) do not equal its own values, and the Results give a third figure for the swollen weight (28.76 mg).
- **Which column is which.** All three columns carry the same heading, "dry-bead weight [mg]". The Results call 52.71 ± 2.32 mg the "average dry-bead weight" and 2.19 ± 0.12 mg "a dry weight", while the Methods say "Eighty-five wet beads were weighed". The paper does not say which column holds which weighing.

## Open checks

- An earlier version of the work (a thesis or preprint by the first or senior author) was not searched for: web access was not available while this repository was prepared.
- The other SI tables (S1, S3–S7) were part of the screen and gave no match; they were not examined further.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-file screen, 2026-12-20).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | RA-016-D5RA08174B-s001.pdf [page 3], colu | `np.random.seed(3)`, then `np.random.normal(52.8785, 2.2017, 24)` | — | 0–23 | 24 of 24 |
| F1B2 | RA-016-D5RA08174B-s001.pdf [page 3], colu | `np.random.seed(3)`, then `np.random.normal(52.879, 2.202, 23)` | — | 8–22 | 15 of 15 |
| F2B1 | RA-016-D5RA08174B-s001.pdf [page 3], colu | `np.random.seed(5)`, then `np.random.normal(2.175, 0.124, 24)` | — | 0–23 | 24 of 24 |
| F3B1 | RA-016-D5RA08174B-s001.pdf [page 4], colu | `np.random.seed(3)`, then `np.random.normal(52.8793, 2.2024, 66)` | — | 24–65 | 42 of 42 |
| F3B2 | RA-016-D5RA08174B-s001.pdf [page 4], colu | `np.random.seed(3)`, then `np.random.normal(52.8793, 2.2023, 66)` | — | 42–65 | 24 of 24 |
| F4B1 | RA-016-D5RA08174B-s001.pdf [page 4], colu | `np.random.seed(5)`, then `np.random.normal(2.175, 0.124, 66)` | — | 24–65 | 42 of 42 |
| F5B1 | RA-016-D5RA08174B-s001.pdf [page 5], colu | `np.random.seed(3)`, then `np.random.normal(52.879, 2.202, 85)` | — | 66–84 | 19 of 19 |
| F5B2 | RA-016-D5RA08174B-s001.pdf [page 5], colu | `np.random.seed(3)`, then `np.random.normal(52.879, 2.202, 76)` | — | 66–75 | 10 of 10 |
| F6B1 | RA-016-D5RA08174B-s001.pdf [page 5], colu | `np.random.seed(5)`, then `np.random.normal(2.175, 0.124, 85)` | — | 66–84 | 19 of 19 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this description |
| `table_s2_bead_masses.csv` | Supplementary Table S2 transcribed from the SI PDF: 85 rows of all three columns, plus the Average and STD rows as printed |
| `replay.py` | regenerates columns 1 and 2 with NumPy and compares every cell; writes `compare.csv` |
| `compare.csv` | published, generated and difference for all 170 cells |
| `checks.py` | summary statistics, rounding pattern, correlations and the column 3 seed scan |
| `screen/` | the CPU `rngdetect screen` of column 3 (input CSV and output JSON) |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgements). "We also acknowledge financial support from the SGR-Gobernación de Santander Grant BPIN 2021000100536."
