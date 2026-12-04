import os
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = r"C:\Users\iamna\FPM_Algorithmic_Lending"
RAW_PATH = os.path.join(BASE_DIR, "data", "processed", "home_credit_ready.csv")
OUT_DIR = os.path.join(BASE_DIR, "outputs")
SENS_CSV = os.path.join(OUT_DIR, "essay1_dpdp_sensitivity.csv")

df = pd.read_csv(RAW_PATH)
features = [
    ("TARGET", "Realized Default Rate (Y)"),
    ("DAYS_BIRTH", "Age in Days (Immutable)"),
    ("NAME_EDUCATION_TYPE", "Education Tier (Immutable)"),
    ("REGION_RATING_CLIENT", "Region Rating (Immutable)"),
    ("AMT_REQ_CREDIT_BUREAU_QRT", "Quarterly Bureau Inquiries (X_man)"),
    ("DAYS_LAST_PHONE_CHANGE", "Days Since Phone Change (X_man)"),
    ("UNVERIFIED_INCOME_RATIO", "Unverified Income Ratio (X_man)"),
    ("EXT_SOURCE_1", "External Score 1 (X_cau)"),
    ("EXT_SOURCE_2", "External Score 2 (X_cau)"),
    ("EXT_SOURCE_3", "External Score 3 (X_cau)"),
    ("ANNUITY_CREDIT_RATIO", "Annuity-to-Credit Ratio (X_cau)"),
    ("BUREAU_DEBT_CREDIT_RATIO", "Bureau Debt-to-Credit Ratio (X_cau)"),
    ("INST_LATE_PAY_RATIO", "Installment Late-Pay Ratio (X_cau)"),
]
g0, g1 = df[df["CODE_GENDER"] == 0], df[df["CODE_GENDER"] == 1]
rows = [{
    "Feature": lbl,
    "Full_Sample": f"{df[c].mean():.3f} ({df[c].std():.3f})",
    "Subgroup_A0": f"{g0[c].mean():.3f} ({g0[c].std():.3f})",
    "Subgroup_A1": f"{g1[c].mean():.3f} ({g1[c].std():.3f})",
    "Mean_Diff_A1_A0": f"{(g1[c].mean() - g0[c].mean()):+.3f}"
} for c, lbl in features]
pd.DataFrame(rows).to_csv(os.path.join(OUT_DIR, "essay1_summary_stats.csv"), index=False)

sens_df = pd.read_csv(SENS_CSV)
etas = sorted(sens_df["Flip_Rate_eta"].unique())
fig, ax = plt.subplots(figsize=(7.2, 3.3), dpi=300)
styles = {
    "M0_Static": ("#627D98", "o-", "M0: Static XGBoost"),
    "M1_Calibrated_EO": ("#0B69A3", "s--", "M1: Calibrated EO"),
    "M2_Causal_Mechanism": ("#199473", "^-", "M2: Causal Recourse Mechanism"),
}
for stg, (col, sty, lbl) in styles.items():
    sub = sens_df[sens_df["Stage"] == stg]
    ax.plot(sub["Flip_Rate_eta"], sub["DPDP_Upper_Bound"], sty, color=col, linewidth=2.0, markersize=6, label=f"{lbl} (Upper Bound)")
    ax.fill_between(sub["Flip_Rate_eta"], sub["DPDP_Lower_Bound"], sub["DPDP_Upper_Bound"], color=col, alpha=0.12)
ax.set_title("DPDP Partial-Identification Equalized Odds Bounds (Home Credit)", fontsize=10.5, fontweight="bold")
ax.set_xlabel("DPDP Attribute Masking Flip Rate (eta)", fontsize=9.5)
ax.set_ylabel("Equalized Odds Disparity Interval", fontsize=9.5)
ax.set_xticks(etas)
ax.legend(frameon=False, fontsize=8.5)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR, "fig_essay1_dpdp_sensitivity.png"))
plt.close()
print("[OK] Essay 1 summary stats and clean Figure 2 generated.")
