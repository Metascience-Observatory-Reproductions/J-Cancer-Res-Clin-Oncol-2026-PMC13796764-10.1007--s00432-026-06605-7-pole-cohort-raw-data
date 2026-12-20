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

# Mutation columns: fixed by row, no random draws
mut_type = ["POLE Mutant"] * 17 + ["POLD1 Mutant"] * 4 + ["Other Variant"] * 5 + ["Wild-type"] * N_WT
acmg = (["Pathogenic"] * 7 + ["Likely Pathogenic"] * 5 + ["VUS"] * 3 + ["Likely Benign"] * 2
        + ["Pathogenic"] * 3 + ["Likely Pathogenic"] * 1
        + ["Pathogenic"] * 2 + ["VUS"] * 2 + ["Likely Benign"] * 1 + ["Wild-type"] * N_WT)

# Write the sheet, numbers rounded to one decimal
with open("generated_raw_data.csv", "w", newline="", encoding="utf-8") as f:
    out = csv.writer(f)
    out.writerow(["Patient ID", "POLE/POLD1 Mutation Status", "Mutation Type", "ACMG Classification",
                  "Age (years)", "Gender", "Tumor Location", "TNM Stage", "Tumor Differentiation",
                  "Tumor Size (cm)", "Received Immunotherapy", "Immunotherapy Drug", "Treatment Line",
                  "Treatment Regimen", "MSI Status", "TMB (mut/Mb)", "PD-L1 Status",
                  "Immunotherapy Response", "Tumor Shrinkage Rate (%)", "PFS (months)", "OS (months)",
                  "TRAE Occurred", "TRAE Grade", "TRAE Type"])
    for i in range(N):
        out.writerow([f"PP-{i + 1:04d}", "Mutant" if i < N_MUT else "Wild-type", mut_type[i], acmg[i],
                      round(age[i], 1), gender[i], location[i], stage[i], differentiation[i],
                      round(size[i], 1), immuno[i], drug[i], line[i], regimen[i], msi[i],
                      round(tmb[i], 1), pdl1[i], response[i],
                      "" if shrink[i] is None else round(shrink[i], 1),
                      round(pfs[i], 1), round(os_[i], 1), trae[i], grade[i], trae_type[i]])
