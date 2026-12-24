# Reproducing data in "Clinical features and prognostic impact of POLE/POLD1 mutations in colorectal cancer treated with immunotherapy" with a random number generator

**Summary**

- Every cell of the sheet "Raw data" in Supplementary Material 3 (`432_2026_6605_MOESM3_ESM.xlsx`), 450 patients × 23 columns, is reproduced by one NumPy program seeded with 42 (`np.random.RandomState(42)`, the stream of `np.random.seed(42)`). That is 7,688 cells drawn from the generator, all reproduced at the printed precision, plus 1,350 cells of three fixed mutation columns and 1,312 "N/A" or blank cells that follow from the drawn values.
- Age and tumour size are normal draws, TMB, PFS and OS are lognormal draws, tumour shrinkage is uniform within a range set by the drawn response, and all 14 categorical columns are `choice()` draws with fixed probabilities.
- Apart from the TMB median 35.2 for the five other-variant rows, the means, SDs and medians in the recipe are numbers the paper or its Supplementary Table 3 reports (for example age 62.3 ± 8.5 vs 60.8 ± 9.2, median PFS 16.0 vs 9.8 months, median TMB 63.8, 44.5 and 8.0 mut/Mb), and several narrowly constrained probabilities equal reported percentages (51.2% male, 57.1% colon, ORR 27.5%, DCR 71.0%, PD-L1 26.6%, irAE 12.7%).
- The sheet is titled "Colorectal Cancer Patient Raw Data (n=450)", and the Methods describe "450 consecutive CRC patients" enrolled. The text does not describe Supplementary Material 3 itself. No passage in the article says the values were simulated.
- Summaries recomputed from the sheet differ from those the paper reports for the same groups (for example ORR 11/13 vs "13/18" in mutant patients; mutant median TMB 48.7 vs 128.6 mut/Mb).

**Paper.** Lang Y., Zhang X., Gong L., Zhu T. "Clinical features and prognostic impact of POLE/POLD1 mutations in colorectal cancer treated with immunotherapy." *Journal of Cancer Research and Clinical Oncology* 2026; 152(12): 240.
[doi:10.1007/s00432-026-06605-7](https://doi.org/10.1007/s00432-026-06605-7) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13796764).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article ([doi:10.1007/s00432-026-06605-7](https://doi.org/10.1007/s00432-026-06605-7), or its [PMC page](https://pmc.ncbi.nlm.nih.gov/articles/PMC13796764/)) and download "Supplementary Material 3", the file `432_2026_6605_MOESM3_ESM.xlsx`. Open the sheet `Raw data`: row 1 is the title "Colorectal Cancer Patient Raw Data (n=450)", row 2 the column names, and rows 3-452 (cells A3:X452) the 450 patients PP-0001 to PP-0450. `raw_data.csv` in this repository is a transcription of those cells, with a first column `Sheet row` giving the spreadsheet row, so you can check it against the original.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/J-Cancer-Res-Clin-Oncol-2026-PMC13796764-10.1007--s00432-026-06605-7-pole-cohort-raw-data.git
   cd J-Cancer-Res-Clin-Oncol-2026-PMC13796764-10.1007--s00432-026-06605-7-pole-cohort-raw-data
   ```
3. **Install.** Python 3, then
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState`, whose stream has not changed between NumPy versions (SciPy is used only by `checks.py`).
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Sheet 'Raw data' of 432_2026_6605_MOESM3_ESM.xlsx, 450 rows x 23 columns after Patient ID
   NumPy legacy RandomState(42), one program; numbers compared after rounding to 1 decimal
     POLE/POLD1 Mutation Status   450 of 450
     Mutation Type                450 of 450
     ACMG Classification          450 of 450
     Age (years)                  450 of 450
     Gender                       450 of 450
     Tumor Location               450 of 450
     TNM Stage                    450 of 450
     Tumor Differentiation        450 of 450
     Tumor Size (cm)              450 of 450
     Received Immunotherapy       450 of 450
     Immunotherapy Drug           450 of 450
     Treatment Line               450 of 450
     Treatment Regimen            450 of 450
     MSI Status                   450 of 450
     TMB (mut/Mb)                 450 of 450
     PD-L1 Status                 450 of 450
     Immunotherapy Response       450 of 450
     Tumor Shrinkage Rate (%)     450 of 450
     PFS (months)                 450 of 450
     OS (months)                  450 of 450
     TRAE Occurred                450 of 450
     TRAE Grade                   450 of 450
     TRAE Type                    450 of 450
   Fixed columns (mutation status, type, ACMG; no draws): 1350 of 1350
   'N/A' or blank cells for untreated / no-TRAE patients: 1312 of 1312
   7688 of 7688 cells drawn from the generator reproduced at the printed precision
   ```
   Success is the last line `7688 of 7688 ...` and exit status 0. It writes `compare.csv` with the published value, the generated value and their difference for every cell.
5. **Check it by hand, without this repository's code.** In any Python session with NumPy:
   ```python
   import numpy as np
   rng = np.random.RandomState(42)
   age = rng.normal(62.3, 8.5, 26)
   print(np.round(age[:5], 1))
   ```
   It prints `[66.5 61.1 67.8 75.2 60.3]`. These are the published `Age (years)` cells E3, E4, E5, E6 and E7 of sheet `Raw data` (patients PP-0001 to PP-0005): 66.5, 61.1, 67.8, 75.2 and 60.3.

## Dataset

The workbook's two sheets are "Supplementary Table 3: Source Data and Statistical Tests for All Figure Panels" and "Raw data", titled "Colorectal Cancer Patient Raw Data (n=450)". The raw-data sheet has one row per patient and 24 columns: ID, mutation status, type and ACMG class, age, gender, location, TNM stage, differentiation, tumour size, immunotherapy and its drug, line and regimen, MSI, TMB, PD-L1, response, tumour shrinkage, PFS, OS and treatment-related adverse events (TRAE).

What the article says about the cohort:

- Methods: "We enrolled 450 consecutive CRC patients to systematically characterize POLE/POLD1 mutational profiles, their associations with clinicopathological features, immunotherapy efficacy, and survival outcomes".
- Methods: "This study was approved by the Institutional Ethics Committee (No. 2025KY136), and informed consent was waived due to the retrospective design."
- Data availability: "The de-identified clinical dataset and variant call files are available from the corresponding author upon reasonable request".
- Results: "the mutant group had a mean age of 65.5 ± 9.3 years (vs. 61.4 ± 9.4 in wild-type)" and "a mean tumor size of 5.8 ± 2.1 cm (vs. 6.0 ± 2.3 cm in wild-type)".

The only sentences with "random" or "illustrat" concern TIL counts in "10 random high-power fields" and the nomogram as "a proof-of-concept model illustrating the incremental prognostic value"; neither refers to the patient data. No passage says the values were simulated or synthetic.

## Finding

The complete program, in the order of the draws (`generate.py`, which also writes the sheet):

```python
import csv
import numpy as np

rng = np.random.RandomState(42)   # the same stream as np.random.seed(42)
N_MUT, N_WT = 26, 424             # rows 1-26 mutant, rows 27-450 wild-type
N = N_MUT + N_WT

# Age (years): normal draws, capped at 85
age = np.concatenate([rng.normal(62.3, 8.5, N_MUT), rng.normal(60.8, 9.2, N_WT)])
age = np.minimum(age, 85)

# Gender, Tumor Location, TNM Stage, Tumor Differentiation: mutant rows, then wild-type rows
gender = list(rng.choice(["Male", "Female"], N_MUT, p=[0.538, 0.462])) \
    + list(rng.choice(["Male", "Female"], N_WT, p=[0.512, 0.488]))
location = list(rng.choice(["Colon", "Rectum"], N_MUT, p=[0.524, 0.476])) \
    + list(rng.choice(["Colon", "Rectum"], N_WT, p=[0.571, 0.429]))
stage = list(rng.choice(["I-II", "III", "IV"], N_MUT, p=[0.385, 0.186, 0.429])) \
    + list(rng.choice(["I-II", "III", "IV"], N_WT, p=[0.358, 0.267, 0.375]))
differentiation = list(rng.choice(["Well", "Moderate", "Poor"], N_MUT, p=[0.133, 0.667, 0.2])) \
    + list(rng.choice(["Well", "Moderate", "Poor"], N_WT, p=[0.192, 0.566, 0.242]))

# Tumor Size (cm): normal draws, raised to at least 1.0
size = np.concatenate([rng.normal(5.8, 2.1, N_MUT), rng.normal(6.0, 2.3, N_WT)])
size = np.maximum(size, 1.0)

# Received Immunotherapy
immuno = list(rng.choice(["Yes", "No"], N_MUT, p=[0.692, 0.308])) \
    + list(rng.choice(["Yes", "No"], N_WT, p=[0.741, 0.259]))

# Immunotherapy Drug, Treatment Line, Treatment Regimen: one patient at a time, treated patients only
DRUGS = ["Pembrolizumab", "Nivolumab", "Tislelizumab", "Sintilimab"]
LINES = ["First-line", "Second-line", "Third-line or later"]
REGIMENS = ["Monotherapy", "Immunotherapy + Chemotherapy", "Immunotherapy + Anti-angiogenic"]
drug, line, regimen = ["N/A"] * N, ["N/A"] * N, ["N/A"] * N
for i in range(N):
    if immuno[i] == "Yes":
        if i < N_MUT:
            drug[i] = rng.choice(DRUGS, p=[0.4, 0.35, 0.15, 0.1])
            line[i] = rng.choice(LINES, p=[0.4, 0.4, 0.2])
            regimen[i] = rng.choice(REGIMENS, p=[0.3, 0.6, 0.1])
        else:
            drug[i] = rng.choice(DRUGS, p=[0.42, 0.32, 0.185, 0.075])
            line[i] = rng.choice(LINES, p=[0.42, 0.35, 0.23])
            regimen[i] = rng.choice(REGIMENS, p=[0.387, 0.523, 0.09])

# MSI Status
msi = list(rng.choice(["MSI-H", "MSI-L", "MSS"], N_MUT, p=[0.3, 0.23, 0.47])) \
    + list(rng.choice(["MSI-H", "MSS"], N_WT, p=[0.1, 0.9]))

# TMB (mut/Mb): lognormal draws; the median differs by mutation type
tmb = np.concatenate([
    rng.lognormal(np.log(63.8), 0.8, 17),   # rows 1-17, POLE Mutant
    rng.lognormal(np.log(44.5), 0.7, 4),    # rows 18-21, POLD1 Mutant
    rng.lognormal(np.log(35.2), 0.6, 5),    # rows 22-26, Other Variant
    rng.lognormal(np.log(8.0), 0.5, N_WT),  # rows 27-450, Wild-type
])

# PD-L1 Status
POS, NEG = "Positive (TPS≥1%)", "Negative (TPS<1%)"
pdl1 = list(rng.choice([POS, NEG], N_MUT, p=[0.75, 0.25])) \
    + list(rng.choice([POS, NEG], N_WT, p=[0.266, 0.734]))

# Immunotherapy Response, then Tumor Shrinkage Rate (%) uniform within the response's range
SHRINK_RANGE = {"CR": (-100, -90), "PR": (-80, -30), "SD": (-29, 19), "PD": (20, 100)}
response, shrink = ["N/A"] * N, [None] * N
for i in range(N):
    if immuno[i] == "Yes":
        if i < N_MUT:
            response[i] = rng.choice(["CR", "PR", "SD", "PD"], p=[0.15, 0.572, 0.222, 0.056])
        else:
            response[i] = rng.choice(["CR", "PR", "SD", "PD"], p=[0.03, 0.245, 0.435, 0.29])
        low, high = SHRINK_RANGE[response[i]]
        shrink[i] = rng.uniform(low, high)

# PFS and OS (months): lognormal draws, one patient at a time
pfs, os_ = [0.0] * N, [0.0] * N
for i in range(N):
    if i < N_MUT:
        pfs[i] = rng.lognormal(np.log(16.0), 0.6)
        os_[i] = rng.lognormal(np.log(77.5), 0.5)
    else:
        pfs[i] = rng.lognormal(np.log(9.8), 0.7)
        os_[i] = rng.lognormal(np.log(22.7), 0.8)

# TRAE Occurred, then TRAE Grade and TRAE Type for each patient with a TRAE
trae = list(rng.choice(["Yes", "No"], N_MUT, p=[0.3, 0.7])) \
    + list(rng.choice(["Yes", "No"], N_WT, p=[0.127, 0.873]))
TYPES = ["Rash", "Diarrhea/Colitis", "Thyroid Dysfunction", "Pneumonitis", "Hepatitis"]
grade, trae_type = ["N/A"] * N, ["N/A"] * N
for i in range(N):
    if trae[i] == "Yes":
        if i < N_MUT:
            grade[i] = rng.choice(["Grade 1-2", "Grade 3-4"], p=[0.944, 0.056])
        else:
            grade[i] = rng.choice(["Grade 1-2", "Grade 3-4"], p=[0.65, 0.35])
        trae_type[i] = rng.choice(TYPES, p=[0.35, 0.25, 0.2, 0.1, 0.1])
# first 96 of 119 lines; the full program is generate.py
```

- **Continuous columns.** Age: `normal(62.3, 8.5)` for the 26 mutant rows and `normal(60.8, 9.2)` for the 424 wild-type rows, capped at 85 (2 cells). Tumour size: `normal(5.8, 2.1)` and `normal(6.0, 2.3)`, raised to 1.0 (8 cells). TMB: lognormal with median 63.8 (17 POLE rows), 44.5 (4 POLD1 rows), 35.2 (5 other-variant rows) and 8.0 (wild-type), σ 0.8, 0.7, 0.6 and 0.5. PFS and OS: lognormal with medians 16.0 and 77.5 (mutant) or 9.8 and 22.7 (wild-type) months, drawn patient by patient. Shrinkage: uniform on −100 to −90 (CR), −80 to −30 (PR), −29 to 19 (SD) or 20 to 100 (PD), after drawing the response. All printed to one decimal.
- **Categorical columns.** Each is `choice(categories, p=probabilities)`, one uniform draw per cell compared with the cumulative probabilities. The sheet fixes each cut point only to an interval; `checks.py` (observation 4) lists every interval and shows that each value in the program lies inside. Where an interval is narrow it contains a percentage the paper reports (observation 5); where it is wide the program uses a round value inside it, and the authors' exact value cannot be recovered.
- **Order.** One stream from seed 42, column by column (mutant rows, then wild-type rows) except for three per-patient loops: drug, line and regimen for each treated patient; response then shrinkage for each treated patient; PFS then OS for every patient; grade then type for each patient with a TRAE.
- **Fixed columns.** Mutation status, mutation type and ACMG class follow the row order and take no draws.
- The paper does not say the values were simulated.

To run and check it, see "How to reproduce".

## Published vs generated values

Eight of the 23 columns, for the first and last rows of the mutant block (sheet rows 3-28) and the first and last rows of the wild-type block (rows 29-452). Generated numbers are rounded to one decimal as printed; `compare.csv` has every cell with the exact draw.

<table>
<tr><th rowspan="2">Sheet row</th><th rowspan="2">Patient ID</th><th colspan="2">Age (years)</th><th colspan="2">Gender</th><th colspan="2">Tumor Size (cm)</th><th colspan="2">TMB (mut/Mb)</th><th colspan="2">Immunotherapy Response</th><th colspan="2">Tumor Shrinkage Rate (%)</th><th colspan="2">PFS (months)</th><th colspan="2">OS (months)</th></tr>
<tr><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th></tr>
<tr><td>3</td><td>PP-0001</td><td>66.5</td><td>66.5</td><td>Female</td><td>Female</td><td>5.2</td><td>5.2</td><td>179.9</td><td>179.9</td><td>N/A</td><td>N/A</td><td></td><td></td><td>9.2</td><td>9.2</td><td>184.2</td><td>184.2</td></tr>
<tr><td>4</td><td>PP-0002</td><td>61.1</td><td>61.1</td><td>Male</td><td>Male</td><td>7.4</td><td>7.4</td><td>26.3</td><td>26.3</td><td>CR</td><td>CR</td><td>-93.8</td><td>-93.8</td><td>10.9</td><td>10.9</td><td>75.9</td><td>75.9</td></tr>
<tr><td>5</td><td>PP-0003</td><td>67.8</td><td>67.8</td><td>Female</td><td>Female</td><td>8.6</td><td>8.6</td><td>47.6</td><td>47.6</td><td>N/A</td><td>N/A</td><td></td><td></td><td>22.3</td><td>22.3</td><td>57.7</td><td>57.7</td></tr>
<tr><td colspan="18">rows omitted, see compare.csv</td></tr>
<tr><td>27</td><td>PP-0025</td><td>57.7</td><td>57.7</td><td>Female</td><td>Female</td><td>5.3</td><td>5.3</td><td>62.2</td><td>62.2</td><td>PR</td><td>PR</td><td>-35.4</td><td>-35.4</td><td>6.9</td><td>6.9</td><td>141.4</td><td>141.4</td></tr>
<tr><td>28</td><td>PP-0026</td><td>63.2</td><td>63.2</td><td>Female</td><td>Female</td><td>9.2</td><td>9.2</td><td>40.7</td><td>40.7</td><td>N/A</td><td>N/A</td><td></td><td></td><td>17.8</td><td>17.8</td><td>117.8</td><td>117.8</td></tr>
<tr><td>29</td><td>PP-0027</td><td>50.2</td><td>50.2</td><td>Male</td><td>Male</td><td>7.3</td><td>7.3</td><td>3.7</td><td>3.7</td><td>PR</td><td>PR</td><td>-63.5</td><td>-63.5</td><td>9.1</td><td>9.1</td><td>11.6</td><td>11.6</td></tr>
<tr><td>30</td><td>PP-0028</td><td>64.3</td><td>64.3</td><td>Male</td><td>Male</td><td>5.3</td><td>5.3</td><td>7.3</td><td>7.3</td><td>PR</td><td>PR</td><td>-30.6</td><td>-30.6</td><td>16.6</td><td>16.6</td><td>38.3</td><td>38.3</td></tr>
<tr><td>31</td><td>PP-0029</td><td>55.3</td><td>55.3</td><td>Male</td><td>Male</td><td>7.6</td><td>7.6</td><td>9.3</td><td>9.3</td><td>SD</td><td>SD</td><td>6.2</td><td>6.2</td><td>19.4</td><td>19.4</td><td>22.5</td><td>22.5</td></tr>
<tr><td colspan="18">rows omitted, see compare.csv</td></tr>
<tr><td>450</td><td>PP-0448</td><td>52.2</td><td>52.2</td><td>Female</td><td>Female</td><td>3.5</td><td>3.5</td><td>5.4</td><td>5.4</td><td>PD</td><td>PD</td><td>95.4</td><td>95.4</td><td>23.0</td><td>23.0</td><td>25.3</td><td>25.3</td></tr>
<tr><td>451</td><td>PP-0449</td><td>56.1</td><td>56.1</td><td>Male</td><td>Male</td><td>7.0</td><td>7.0</td><td>6.5</td><td>6.5</td><td>N/A</td><td>N/A</td><td></td><td></td><td>9.2</td><td>9.2</td><td>17.4</td><td>17.4</td></tr>
<tr><td>452</td><td>PP-0450</td><td>51.1</td><td>51.1</td><td>Female</td><td>Female</td><td>7.8</td><td>7.8</td><td>4.0</td><td>4.0</td><td>PD</td><td>PD</td><td>26.9</td><td>26.9</td><td>7.9</td><td>7.9</td><td>6.6</td><td>6.6</td></tr>
</table>

The two capped ages are sheet rows 207 and 237 (draws 85.83 and 96.25, printed 85.0); the eight tumour sizes printed 1.0 come from draws between −0.94 and 0.91.

## Supporting observations (`python checks.py`)

1. **Group sizes.** The sheet has 26 mutant and 424 wild-type patients, with 13 and 327 receiving immunotherapy. The paper's immunotherapy cohort is "18 mutant vs 314 wild-type" (Supp. Table 3), Fig. 2 gives "mutant, n = 21", and Fig. 3B "mutant: n = 18; wild-type: n = 345".
2. **Recomputed summaries.** Few summaries recomputed from the sheet equal the reported ones. Mutant age is 61.00 ± 7.98 in the sheet against 62.3 ± 8.5 (Supp. Table 3) and 65.5 ± 9.3 (Results); ORR is 11/13 (84.6%) and 99/327 (30.3%) against "13/18" and "86/314"; mutant median TMB is 48.7 against 128.6 mut/Mb; any-grade TRAE among treated patients is 30.8% and 12.5% against 88.9% and 65.3%; mean shrinkage is −43.60 and −3.67% against "48.2 ± 15.3%" and "12.5 ± 8.7%". Two that agree: wild-type stage I-II 35.8% and moderately differentiated 56.6%. The age t-test on the sheet gives p = 0.998 against a reported 0.312.
3. **Bounds.** Age reaches 85.0 exactly twice and tumour size 1.0 exactly eight times. Every shrinkage value lies in the range of its response: CR −99.0 to −90.0, PR −79.3 to −30.1, SD −28.7 to 18.5, PD 20.7 to 99.7.
4. **Choice intervals.** All 14 categorical columns split into contiguous runs of the uniform draws, in both groups, and every probability in the program lies inside the interval the sheet allows.
5. **Reported percentages inside narrow intervals.** Wild-type cut points: male 51.2% (Supp. Table 3) in (0.5117, 0.5188]; colon 57.1% (Results) in (0.5706, 0.5787]; stage I-II 35.8% in (0.3555, 0.3601]; immunotherapy 314/424 = 0.7406 in (0.7387, 0.7423]; ORR 27.5% in (0.2737, 0.2775]; DCR 71.0% in (0.7093, 0.7137]; PD-L1 positive 26.6% (Results) in (0.2657, 0.2661]; irAE 12.7% (Results) in (0.1269, 0.1273].
6. **Constants.** The normal means and SDs, and the lognormal medians, are numbers the paper or its Supplementary Table 3 reports, apart from the TMB median 35.2 (see "Not explained"). The abstract gives "median progression-free survival (16.0 vs. 9.8 months) and overall survival (77.5 vs. 22.7 months)"; the Results give "POLE mutant had a median TMB of 63.8 mut/MB, POLD1 mutant 44.5 mut/MB" and "while wild-type only 8.0 mut/MB".
7. **Supplementary Table 1.** For the 26 mutant patient IDs, Supplementary Material 1 (`432_2026_6605_MOESM1_ESM.xlsx`, transcribed in `supp_table1_excerpt.csv`) agrees with "Raw data" on the gene for 21, the ACMG class for 15, MSI status for 8 and TMB for none (PP-0001: TMB 124.7 and MSI-H vs 179.9 and MSI-L). Its VAF and TMB columns gave no match in a default `rngdetect` CPU screen (`screen/`).

## Figures

The sheet's columns correspond to panels in Figs. 2-6 (tumour size box plot, Fig. 2D; shrinkage, Fig. 3B; PFS, Fig. 3C; TMB, Fig. 4A; OS, Fig. 6A), but the captions give other group sizes (mutant n = 21 in Fig. 2 and n = 18 in Fig. 3B), so those panels were not drawn point for point from this sheet. No overlay was made: the article is CC BY-NC-ND 4.0, and the figures are raster images whose values cannot be read point by point; see "Open checks".

## Not explained

- The exact probabilities of the `choice()` columns where the sheet allows a wide interval (mostly the 26 mutant rows), the lower bound of the age cap (no draw falls below 30.98) and the upper bound of the size floor (no draw exceeds 13.22). Any value inside the intervals gives the same sheet.
- The TMB median 35.2 for the five other-variant rows is not stated in the article (the Results give 54.6 for a "POLE&POLD1 co-mutant" group, which the sheet does not have).
- Why the summaries in the paper differ from the sheet (observations 1, 2 and 7).

## Open checks

- A panel-by-panel comparison of Figs. 2-6 with the sheet (Kaplan-Meier curves, box plots) was not made.
- No earlier version (preprint, thesis or conference abstract) was searched for.
- Supplementary Material 4 (`432_2026_6605_MOESM4_ESM.docx`, a STROBE flow diagram) and Material 2 (sample accessions) were looked at but not analysed.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-20).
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

## Technical notes

- NumPy's legacy `normal` and `lognormal` use the polar method, which consumes uniform doubles in pairs and caches the second normal; consecutive calls (17, 4 and 5 TMB draws) therefore continue one normal stream. In the screen's normal-stream positions, age is draws 0-449 and tumour size 1872-2321; between them the four categorical columns use 1,800 uniform doubles.
- `choice(a, p=p)` draws one double per cell and returns the first category whose cumulative probability exceeds it, so each column is fixed by the order of the categories and the cumulative cut points.
- After tumour size, the stream is: immunotherapy (450 doubles), drug/line/regimen (3 × 340), MSI (450), TMB (450 normals), PD-L1 (450), response/shrinkage (2 × 340), PFS/OS (900 normals), TRAE (450), grade/type (2 × 69).

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 432_2026_6605_MOESM3_ESM.xlsx [Raw data] | `np.random.seed(42)`, then `np.random.normal(60.8, 9.2, 450)` | — | 26–449 | 420 of 420 |
| F1B2 | 432_2026_6605_MOESM3_ESM.xlsx [Raw data] | `np.random.seed(42)`, then `np.random.normal(6, 2.3, 2322)` | — | 1898–2321 | 410 of 410 |
| F1B3 | 432_2026_6605_MOESM3_ESM.xlsx [Raw data] | `np.random.seed(42)`, then `np.random.normal(62.3, 8.5, 26)` | — | 0–25 | 26 of 26 |
| F1B4 | 432_2026_6605_MOESM3_ESM.xlsx [Raw data] | `np.random.seed(42)`, then `np.random.normal(5.8, 2.1, 1898)` | — | 1872–1897 | 26 of 26 |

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
| `raw_data.csv` | sheet "Raw data" of `432_2026_6605_MOESM3_ESM.xlsx`, transcribed, with the spreadsheet row |
| `generate.py` | the complete generating program; writes `generated_raw_data.csv` (not committed) |
| `replay.py` | regenerates every cell and compares; writes `compare.csv`; exits 1 on any mismatch |
| `compare.csv` | published, generated (exact draw) and diff for every cell |
| `checks.py` | observations 1-7 |
| `supp_table1_excerpt.csv` | patient ID, gene, ACMG, VAF, MSI and TMB columns of Supplementary Table 1, transcribed |
| `screen/` | the Supplementary Table 1 VAF and TMB columns and their `rngdetect` screen output |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "No."
