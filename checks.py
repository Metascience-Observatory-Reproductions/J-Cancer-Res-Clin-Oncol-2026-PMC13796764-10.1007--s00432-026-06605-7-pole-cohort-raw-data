"""Supporting observations for the sheet "Raw data" (raw_data.csv).

1-3 need no generator: summaries recomputed from the sheet and compared with the numbers the
paper reports. 4-5 use the seed-42 stream to show which choice probabilities the sheet allows.
"""
import csv

import numpy as np
from scipy import stats

with open("raw_data.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
MUT = [r for r in rows if r["POLE/POLD1 Mutation Status"] == "Mutant"]
WT = [r for r in rows if r["POLE/POLD1 Mutation Status"] == "Wild-type"]


def num(group, col):
    return np.array([float(r[col]) for r in group if r[col] != ""])


def pct(group, col, value, among=None):
    g = [r for r in group if among is None or among(r)]
    k = sum(r[col] == value for r in g)
    return f"{100 * k / len(g):.1f}% ({k}/{len(g)})"


def msd(x):
    return f"{x.mean():.2f} ± {x.std(ddof=1):.2f}"


print("1. Group sizes in the sheet and in the paper")
treated_m = [r for r in MUT if r["Received Immunotherapy"] == "Yes"]
treated_w = [r for r in WT if r["Received Immunotherapy"] == "Yes"]
print(f"   sheet: {len(MUT)} mutant, {len(WT)} wild-type; received immunotherapy {len(treated_m)} mutant, "
      f"{len(treated_w)} wild-type")
print("   paper: 26 vs 424 (Supp. Table 3, Fig. 1); 'mutant, n = 21' (Fig. 2); immunotherapy cohort "
      "'18 mutant vs 314 wild-type' (Supp. Table 3); 'mutant: n = 18; wild-type: n = 345' (Fig. 3B)")

print("2. Summaries recomputed from the sheet vs the numbers the paper reports")
lines = [
    ("Age, mutant (mean ± SD)", msd(num(MUT, "Age (years)")), "62.3 ± 8.5 (Supp. T3); 65.5 ± 9.3 (Results)"),
    ("Age, wild-type", msd(num(WT, "Age (years)")), "60.8 ± 9.2 (Supp. T3); 61.4 ± 9.4 (Results)"),
    ("Tumor size, mutant", msd(num(MUT, "Tumor Size (cm)")), "5.8 ± 2.1 (Results)"),
    ("Tumor size, wild-type", msd(num(WT, "Tumor Size (cm)")), "6.0 ± 2.3 (Results)"),
    ("Male, mutant", pct(MUT, "Gender", "Male"), "53.8% (Supp. T3); 61.9% (Results)"),
    ("Male, wild-type", pct(WT, "Gender", "Male"), "51.2% (Supp. T3); 57.5% (Results)"),
    ("Colon, mutant", pct(MUT, "Tumor Location", "Colon"), "69.2% (Supp. T3); 52.4% (Results)"),
    ("Colon, wild-type", pct(WT, "Tumor Location", "Colon"), "65.3% (Supp. T3); 57.1% (Results)"),
    ("Stage I-II, mutant", pct(MUT, "TNM Stage", "I-II"), "38.5% (Supp. T3)"),
    ("Stage I-II, wild-type", pct(WT, "TNM Stage", "I-II"), "35.8% (Supp. T3)"),
    ("Stage IV, mutant", pct(MUT, "TNM Stage", "IV"), "42.9% (Results)"),
    ("Stage IV, wild-type", pct(WT, "TNM Stage", "IV"), "37.5% (Results)"),
    ("Moderate diff., mutant", pct(MUT, "Tumor Differentiation", "Moderate"), "66.7% (Results)"),
    ("Moderate diff., wild-type", pct(WT, "Tumor Differentiation", "Moderate"), "56.6% (Results)"),
]
treated = lambda r: r["Received Immunotherapy"] == "Yes"
orr = lambda g: sum(r["Immunotherapy Response"] in ("CR", "PR") for r in g)
dcr = lambda g: sum(r["Immunotherapy Response"] in ("CR", "PR", "SD") for r in g)
lines += [
    ("ORR, mutant", f"{100 * orr(treated_m) / len(treated_m):.1f}% ({orr(treated_m)}/{len(treated_m)})", "72.2% (13/18)"),
    ("ORR, wild-type", f"{100 * orr(treated_w) / len(treated_w):.1f}% ({orr(treated_w)}/{len(treated_w)})", "27.5% (86/314)"),
    ("DCR, mutant", f"{100 * dcr(treated_m) / len(treated_m):.1f}% ({dcr(treated_m)}/{len(treated_m)})", "94.4% (17/18)"),
    ("DCR, wild-type", f"{100 * dcr(treated_w) / len(treated_w):.1f}% ({dcr(treated_w)}/{len(treated_w)})", "71.0% (223/314)"),
    ("Shrinkage, mutant (mean ± SD)", msd(num(MUT, "Tumor Shrinkage Rate (%)")), "'mean shrinkage 48.2 ± 15.3%' (Supp. T3)"),
    ("Shrinkage, wild-type", msd(num(WT, "Tumor Shrinkage Rate (%)")), "'mean shrinkage 12.5 ± 8.7%' (Supp. T3)"),
    ("PFS median, mutant (all 26)", f"{np.median(num(MUT, 'PFS (months)')):.2f}", "16.0 (Supp. T3, Results)"),
    ("PFS median, wild-type", f"{np.median(num(WT, 'PFS (months)')):.2f}", "9.8"),
    ("OS median, mutant", f"{np.median(num(MUT, 'OS (months)')):.2f}", "77.5"),
    ("OS median, wild-type", f"{np.median(num(WT, 'OS (months)')):.2f}", "22.7"),
    ("TMB median (IQR), mutant",
     "{:.1f} ({:.1f}-{:.1f})".format(*np.percentile(num(MUT, "TMB (mut/Mb)"), [50, 25, 75])), "128.6 (85.2-175.3)"),
    ("TMB median (IQR), wild-type",
     "{:.1f} ({:.1f}-{:.1f})".format(*np.percentile(num(WT, "TMB (mut/Mb)"), [50, 25, 75])), "8.7 (5.3-12.1)"),
    ("PD-L1 positive, mutant", pct(MUT, "PD-L1 Status", "Positive (TPS≥1%)"), "84.6%"),
    ("PD-L1 positive, wild-type", pct(WT, "PD-L1 Status", "Positive (TPS≥1%)"), "38.2%"),
    ("Any TRAE, treated mutant", pct(MUT, "TRAE Occurred", "Yes", treated), "88.9%"),
    ("Any TRAE, treated wild-type", pct(WT, "TRAE Occurred", "Yes", treated), "65.3%"),
    ("Grade 3-4 TRAE, treated mutant", pct(MUT, "TRAE Grade", "Grade 3-4", treated), "5.6%"),
    ("Grade 3-4 TRAE, treated wild-type", pct(WT, "TRAE Grade", "Grade 3-4", treated), "18.5%"),
]
print(f"   {'quantity':34s} {'sheet':22s} paper")
for name, sheet, paper in lines:
    print(f"   {name:34s} {sheet:22s} {paper}")
t = stats.ttest_ind(num(MUT, "Age (years)"), num(WT, "Age (years)"))
print(f"   Age t-test (Student) on the sheet: p = {t.pvalue:.3f}; Supp. Table 3 reports p = 0.312")
t = stats.ttest_ind(num(MUT, "Tumor Size (cm)"), num(WT, "Tumor Size (cm)"))
print(f"   Tumor size t-test on the sheet: p = {t.pvalue:.3f}; Fig. 2D reports p = 0.7189")

print("3. Bounds and ranges")
age, size = num(rows, "Age (years)"), num(rows, "Tumor Size (cm)")
print(f"   Age: max {age.max()} occurs {int(np.sum(age == age.max()))} times; Tumor size: min {size.min()} "
      f"occurs {int(np.sum(size == size.min()))} times (the cap at 85 and the floor at 1.0)")
for resp in ["CR", "PR", "SD", "PD"]:
    s = np.array([float(r["Tumor Shrinkage Rate (%)"]) for r in rows if r["Immunotherapy Response"] == resp])
    print(f"   Shrinkage for {resp}: n = {len(s)}, range {s.min()} to {s.max()}")

# 4-5: the stream. Each categorical column is drawn with choice(p=...), which compares one uniform
# draw per cell with the cumulative probabilities; the sheet fixes each cut point to an interval.
rng = np.random.RandomState(42)
rng.normal(size=450)                     # age
u_cat = rng.random_sample(1800)          # gender, location, stage, differentiation
rng.normal(size=450)                     # tumor size
U = rng.random_sample(6000)              # everything after (normal draws in between are skipped below)
imm = np.array([r["Received Immunotherapy"] == "Yes" for r in rows])
tr = np.array([r["TRAE Occurred"] == "Yes" for r in rows])
mut = np.arange(450) < 26
ALL = np.ones(450, bool)
# (column, uniforms per affected row, rows, generated-probabilities used in replay.py: mutant, wild-type)
spec = [
    ("Gender", u_cat[0:450], ALL, [0.538], [0.512]),
    ("Tumor Location", u_cat[450:900], ALL, [0.524], [0.571]),
    ("TNM Stage", u_cat[900:1350], ALL, [0.385, 0.571], [0.358, 0.625]),
    ("Tumor Differentiation", u_cat[1350:1800], ALL, [0.133, 0.8], [0.192, 0.758]),
    ("Received Immunotherapy", U[0:450], ALL, [0.692], [0.741]),
    ("Immunotherapy Drug", U[450 + 3 * np.arange(340)], imm, [0.4, 0.75, 0.9], [0.42, 0.74, 0.925]),
    ("Treatment Line", U[451 + 3 * np.arange(340)], imm, [0.4, 0.8], [0.42, 0.77]),
    ("Treatment Regimen", U[452 + 3 * np.arange(340)], imm, [0.3, 0.9], [0.387, 0.91]),
    ("MSI Status", U[1470:1920], ALL, [0.3, 0.53], [0.1]),
    # 1920-2487: the 450 lognormal TMB draws
    ("PD-L1 Status", U[2488:2938], ALL, [0.75], [0.266]),
    ("Immunotherapy Response", U[2938 + 2 * np.arange(340)], imm, [0.15, 0.722, 0.944], [0.03, 0.275, 0.71]),
    # 3618-4747: 900 lognormal PFS/OS draws
    ("TRAE Occurred", U[4748:5198], ALL, [0.3], [0.127]),
    ("TRAE Grade", U[5198 + 2 * np.arange(69)], tr, [0.944], [0.65]),
    ("TRAE Type", U[5199 + 2 * np.arange(69)], tr, [0.35, 0.6, 0.8, 0.9], [0.35, 0.6, 0.8, 0.9]),
]
print("4. Cut points of every choice() column: the interval the sheet allows, and the value replay.py uses")
print("   (categories in the order of the cumulative probabilities; mutant rows, then wild-type rows)")
all_inside = True
for col, u, rowmask, cm, cw in spec:
    vals = np.array([r[col] for r in rows])[rowmask]
    for gname, gmask, cuts_used in [("mutant", mut[rowmask], cm), ("wild-type", ~mut[rowmask], cw)]:
        uu, vv = u[gmask], vals[gmask]
        order = np.argsort(uu)
        su, sv = uu[order], vv[order]
        cats, intervals = [sv[0]], []
        for k in range(1, len(sv)):
            if sv[k] != sv[k - 1]:
                cats.append(sv[k])
                intervals.append((su[k - 1], su[k]))
        runs_ok = len(cats) == len(set(cats))
        if len(intervals) == len(cuts_used):
            inside = all(lo < c <= hi for (lo, hi), c in zip(intervals, cuts_used))
        else:   # a category with no row (e.g. no mutant Grade 3-4): only the highest draw bounds the cut
            inside = all(su.max() < c for c in cuts_used[len(intervals):])
        all_inside &= runs_ok and inside
        txt = ", ".join(f"({lo:.4f}, {hi:.4f}]" for lo, hi in intervals) or f"above {su.max():.4f}"
        print(f"   {col:23s} {gname:9s} {' < '.join(cats)}: cuts in {txt}; used {cuts_used}; "
              f"categories contiguous: {runs_ok}, used cuts inside: {inside}")
print(f"   every column separates into contiguous runs and every cut used lies inside: {all_inside}")

print("5. Reported percentages that fall inside the allowed cut intervals (wild-type, the narrow ones)")
checks = [("Male 51.2% (Supp. T3)", 0.512, u_cat[26:450], "Gender", "Male"),
          ("Colon 57.1% (Results)", 0.571, u_cat[476:900], "Tumor Location", "Colon"),
          ("Stage I-II 35.8% (Supp. T3)", 0.358, u_cat[926:1350], "TNM Stage", "I-II"),
          ("Received immunotherapy 314/424", 314 / 424, U[26:450], "Received Immunotherapy", "Yes")]
for name, p, uu, col, first in checks:
    v = np.array([r[col] for r in WT])
    lo, hi = uu[v == first].max(), uu[v != first].min()
    print(f"   {name}: cut must lie in ({lo:.4f}, {hi:.4f}]; {p:.4f} inside: {lo < p <= hi}")
resp_u = U[2938 + 2 * np.arange(340)][~mut[imm]]
rv = np.array([r["Immunotherapy Response"] for r in rows])[imm][~mut[imm]]
lo, hi = resp_u[np.isin(rv, ["CR", "PR"])].max(), resp_u[np.isin(rv, ["SD", "PD"])].min()
print(f"   ORR 27.5% (wild-type): CR+PR cut in ({lo:.4f}, {hi:.4f}]; inside: {lo < 0.275 <= hi}")
lo, hi = resp_u[rv != "PD"].max(), resp_u[rv == "PD"].min()
print(f"   DCR 71.0% (wild-type): CR+PR+SD cut in ({lo:.4f}, {hi:.4f}]; inside: {lo < 0.710 <= hi}")
for name, p, uu, col, first in [
        ("PD-L1 positive 26.6% (Results)", 0.266, U[2514:2938], "PD-L1 Status", "Positive (TPS≥1%)"),
        ("irAE/TRAE 12.7% (Results)", 0.127, U[4774:5198], "TRAE Occurred", "Yes")]:
    v = np.array([r[col] for r in WT])
    lo, hi = uu[v == first].max(), uu[v != first].min()
    print(f"   {name}: cut must lie in ({lo:.4f}, {hi:.4f}]; {p:.4f} inside: {lo < p <= hi}")

print("6. Constants of the continuous columns (fitted exactly by replay.py) and where the paper reports them")
const = [
    ("Age, normal mean ± SD", "62.3 ± 8.5 / 60.8 ± 9.2", "Supp. Table 3: 'Mutant group mean age 62.3 ± 8.5 years; wild-type group 60.8 ± 9.2 years'"),
    ("Tumor size, normal mean ± SD", "5.8 ± 2.1 / 6.0 ± 2.3", "Results: 'a mean tumor size of 5.8 ± 2.1 cm (vs. 6.0 ± 2.3 cm in wild-type)'"),
    ("TMB, lognormal median", "63.8 POLE / 44.5 POLD1 / 35.2 other / 8.0 wild-type",
     "Results: 'POLE mutant had a median TMB of 63.8 mut/MB, POLD1 mutant 44.5 mut/MB, ... while wild-type only 8.0 mut/MB'"),
    ("PFS, lognormal median", "16.0 / 9.8", "Supp. Table 3: 'Mutant group median PFS 16.0 months ... wild-type group median PFS 9.8 months'"),
    ("OS, lognormal median", "77.5 / 22.7", "Supp. Table 3: 'Mutant group median OS 77.5 months ... wild-type group median OS 22.7 months'"),
]
for name, used, where in const:
    print(f"   {name:30s} {used:52s} {where}")

print("7. Supplementary Table 1 (432_2026_6605_MOESM1_ESM.xlsx; supp_table1_excerpt.csv) vs the same patient IDs in 'Raw data'")
with open("supp_table1_excerpt.csv", encoding="utf-8") as f:
    st1 = list(csv.DictReader(f))
raw = {r["Patient ID"]: r for r in rows}
gene_raw = {"POLE Mutant": "POLE", "POLD1 Mutant": "POLD1"}
n = len(st1)
same_gene = sum(gene_raw.get(raw[s["De-identified Patient ID"]]["Mutation Type"]) == s["Gene"] for s in st1)
same_acmg = sum(s["ACMG Classification"].split(" (")[0] == raw[s["De-identified Patient ID"]]["ACMG Classification"]
                for s in st1)
same_msi = sum(s["MSI Status"] == raw[s["De-identified Patient ID"]]["MSI Status"] for s in st1)
same_tmb = sum(float(s["TMB (mut/Mb)"]) == float(raw[s["De-identified Patient ID"]]["TMB (mut/Mb)"]) for s in st1)
print(f"   {n} patients listed; same gene {same_gene}/{n}, same ACMG class {same_acmg}/{n}, "
      f"same MSI status {same_msi}/{n}, same TMB {same_tmb}/{n}")
for s in st1[:3]:
    r = raw[s["De-identified Patient ID"]]
    print(f"   {s['De-identified Patient ID']}: Supp. Table 1 {s['Gene']}, {s['MSI Status']}, TMB {s['TMB (mut/Mb)']}; "
          f"Raw data {r['Mutation Type']}, {r['MSI Status']}, TMB {r['TMB (mut/Mb)']}")
print("   VAF and TMB columns of Supp. Table 1 screened with rngdetect (default CPU "
      "screen): no match (screen/supp_table1_vaf_tmb.screen.json)")
