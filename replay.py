"""Regenerate the sheet "Raw data" of 432_2026_6605_MOESM3_ESM.xlsx (Lang et al. 2026)
from NumPy's legacy RandomState seeded with 42, and compare every cell with raw_data.csv.

Writes compare.csv (published, generated, diff for every cell); exits 1 on any mismatch.
The recipe is the same as generate.py, kept here with the exact (unrounded) draws.
"""
import csv
import sys

import numpy as np

N_MUT, N_WT = 26, 424
N = N_MUT + N_WT
POS, NEG = "Positive (TPS≥1%)", "Negative (TPS<1%)"


def two_groups(rng, cats, p_mut, p_wt):
    return list(rng.choice(cats, N_MUT, p=p_mut)) + list(rng.choice(cats, N_WT, p=p_wt))


def regenerate():
    rng = np.random.RandomState(42)
    g = {}
    age = np.concatenate([rng.normal(62.3, 8.5, N_MUT), rng.normal(60.8, 9.2, N_WT)])
    g["Age (years)"] = list(np.minimum(age, 85))
    g["Gender"] = two_groups(rng, ["Male", "Female"], [0.538, 0.462], [0.512, 0.488])
    g["Tumor Location"] = two_groups(rng, ["Colon", "Rectum"], [0.524, 0.476], [0.571, 0.429])
    g["TNM Stage"] = two_groups(rng, ["I-II", "III", "IV"], [0.385, 0.186, 0.429], [0.358, 0.267, 0.375])
    g["Tumor Differentiation"] = two_groups(rng, ["Well", "Moderate", "Poor"],
                                            [0.133, 0.667, 0.2], [0.192, 0.566, 0.242])
    size = np.concatenate([rng.normal(5.8, 2.1, N_MUT), rng.normal(6.0, 2.3, N_WT)])
    g["Tumor Size (cm)"] = list(np.maximum(size, 1.0))
    g["Received Immunotherapy"] = two_groups(rng, ["Yes", "No"], [0.692, 0.308], [0.741, 0.259])

    drugs = ["Pembrolizumab", "Nivolumab", "Tislelizumab", "Sintilimab"]
    lines = ["First-line", "Second-line", "Third-line or later"]
    regimens = ["Monotherapy", "Immunotherapy + Chemotherapy", "Immunotherapy + Anti-angiogenic"]
    drug, line, regimen = ["N/A"] * N, ["N/A"] * N, ["N/A"] * N
    for i in range(N):
        if g["Received Immunotherapy"][i] == "Yes":
            if i < N_MUT:
                drug[i] = str(rng.choice(drugs, p=[0.4, 0.35, 0.15, 0.1]))
                line[i] = str(rng.choice(lines, p=[0.4, 0.4, 0.2]))
                regimen[i] = str(rng.choice(regimens, p=[0.3, 0.6, 0.1]))
            else:
                drug[i] = str(rng.choice(drugs, p=[0.42, 0.32, 0.185, 0.075]))
                line[i] = str(rng.choice(lines, p=[0.42, 0.35, 0.23]))
                regimen[i] = str(rng.choice(regimens, p=[0.387, 0.523, 0.09]))
    g["Immunotherapy Drug"], g["Treatment Line"], g["Treatment Regimen"] = drug, line, regimen

    g["MSI Status"] = (list(rng.choice(["MSI-H", "MSI-L", "MSS"], N_MUT, p=[0.3, 0.23, 0.47]))
                       + list(rng.choice(["MSI-H", "MSS"], N_WT, p=[0.1, 0.9])))
    g["TMB (mut/Mb)"] = list(np.concatenate([
        rng.lognormal(np.log(63.8), 0.8, 17),
        rng.lognormal(np.log(44.5), 0.7, 4),
        rng.lognormal(np.log(35.2), 0.6, 5),
        rng.lognormal(np.log(8.0), 0.5, N_WT)]))
    g["PD-L1 Status"] = two_groups(rng, [POS, NEG], [0.75, 0.25], [0.266, 0.734])

    ranges = {"CR": (-100, -90), "PR": (-80, -30), "SD": (-29, 19), "PD": (20, 100)}
    response, shrink = ["N/A"] * N, [None] * N
    for i in range(N):
        if g["Received Immunotherapy"][i] == "Yes":
            p = [0.15, 0.572, 0.222, 0.056] if i < N_MUT else [0.03, 0.245, 0.435, 0.29]
            response[i] = str(rng.choice(["CR", "PR", "SD", "PD"], p=p))
            shrink[i] = rng.uniform(*ranges[response[i]])
    g["Immunotherapy Response"], g["Tumor Shrinkage Rate (%)"] = response, shrink

    pfs, os_ = [], []
    for i in range(N):
        if i < N_MUT:
            pfs.append(rng.lognormal(np.log(16.0), 0.6))
            os_.append(rng.lognormal(np.log(77.5), 0.5))
        else:
            pfs.append(rng.lognormal(np.log(9.8), 0.7))
            os_.append(rng.lognormal(np.log(22.7), 0.8))
    g["PFS (months)"], g["OS (months)"] = pfs, os_

    g["TRAE Occurred"] = two_groups(rng, ["Yes", "No"], [0.3, 0.7], [0.127, 0.873])
    types = ["Rash", "Diarrhea/Colitis", "Thyroid Dysfunction", "Pneumonitis", "Hepatitis"]
    grade, ttype = ["N/A"] * N, ["N/A"] * N
    for i in range(N):
        if g["TRAE Occurred"][i] == "Yes":
            pg = [0.944, 0.056] if i < N_MUT else [0.65, 0.35]
            grade[i] = str(rng.choice(["Grade 1-2", "Grade 3-4"], p=pg))
            ttype[i] = str(rng.choice(types, p=[0.35, 0.25, 0.2, 0.1, 0.1]))
    g["TRAE Grade"], g["TRAE Type"] = grade, ttype

    # Fixed columns (no random draws)
    g["Patient ID"] = [f"PP-{i + 1:04d}" for i in range(N)]
    g["POLE/POLD1 Mutation Status"] = ["Mutant"] * N_MUT + ["Wild-type"] * N_WT
    g["Mutation Type"] = ["POLE Mutant"] * 17 + ["POLD1 Mutant"] * 4 + ["Other Variant"] * 5 + ["Wild-type"] * N_WT
    g["ACMG Classification"] = (["Pathogenic"] * 7 + ["Likely Pathogenic"] * 5 + ["VUS"] * 3 + ["Likely Benign"] * 2
                                + ["Pathogenic"] * 3 + ["Likely Pathogenic"] * 1
                                + ["Pathogenic"] * 2 + ["VUS"] * 2 + ["Likely Benign"] * 1 + ["Wild-type"] * N_WT)
    for k in g:
        g[k] = [str(v) if isinstance(v, np.str_) else v for v in g[k]]
    return g


NUMERIC = ["Age (years)", "Tumor Size (cm)", "TMB (mut/Mb)", "Tumor Shrinkage Rate (%)",
           "PFS (months)", "OS (months)"]
FIXED = ["POLE/POLD1 Mutation Status", "Mutation Type", "ACMG Classification"]


def main():
    with open("raw_data.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    cols = [c for c in rows[0].keys() if c not in ("Sheet row", "Patient ID")]
    gen = regenerate()

    out_rows = []
    drawn_ok = drawn_n = fixed_ok = fixed_n = na_ok = na_n = 0
    per_col = {}
    for i, r in enumerate(rows):
        o = {"Sheet row": r["Sheet row"], "Patient ID": r["Patient ID"]}
        if r["Patient ID"] != gen["Patient ID"][i]:
            print("Patient ID mismatch at", r["Sheet row"])
        for c in cols:
            pub, g = r[c], gen[c][i]
            if c in NUMERIC and g is not None:
                same = pub != "" and round(g, 1) == float(pub)
                o[c + "_published"], o[c + "_generated"] = pub, repr(float(g))
                d = float(pub) - g if pub != "" else float("nan")
                o[c + "_diff"] = "0" if d == 0 else f"{d:.2e}"
                kind = "drawn"
            else:
                gtxt = "" if g is None else g
                same = pub == gtxt
                o[c + "_published"], o[c + "_generated"], o[c + "_diff"] = pub, gtxt, ""
                kind = "fixed" if c in FIXED else ("na" if gtxt in ("N/A", "") else "drawn")
            ok_n = per_col.setdefault(c, [0, 0])
            ok_n[0] += same
            ok_n[1] += 1
            if kind == "drawn":
                drawn_ok += same
                drawn_n += 1
            elif kind == "fixed":
                fixed_ok += same
                fixed_n += 1
            else:
                na_ok += same
                na_n += 1
        out_rows.append(o)

    with open("compare.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0].keys()))
        w.writeheader()
        w.writerows(out_rows)

    print("Sheet 'Raw data' of 432_2026_6605_MOESM3_ESM.xlsx, 450 rows x 23 columns after Patient ID")
    print("NumPy legacy RandomState(42), one program; numbers compared after rounding to 1 decimal")
    for c in cols:
        print(f"  {c:28s} {per_col[c][0]:3d} of {per_col[c][1]:3d}")
    print(f"Fixed columns (mutation status, type, ACMG; no draws): {fixed_ok} of {fixed_n}")
    print(f"'N/A' or blank cells for untreated / no-TRAE patients: {na_ok} of {na_n}")
    print(f"{drawn_ok} of {drawn_n} cells drawn from the generator reproduced at the printed precision")
    ok = drawn_ok == drawn_n and fixed_ok == fixed_n and na_ok == na_n
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
