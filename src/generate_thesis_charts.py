"""
Thesis Figure Generator.

Builds publication-resolution figures summarizing origination (Module 1 / Essay 1)
and longitudinal servicing (Module 2 / Essay 2) results from exported CSVs.

Outputs:
  - outputs/fig1_module1_origination.png
  - outputs/fig2_module2_monitoring.png
"""
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

OUT_DIR = r"C:\Users\iamna\FPM_Algorithmic_Lending\outputs"
m1 = pd.read_csv(os.path.join(OUT_DIR, "module1_m0_m2_results.csv"))
m2 = pd.read_csv(os.path.join(OUT_DIR, "module2_m3_m4_results.csv"))

plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})

# Figure 1: Module 1 (Origination M0 -> M1 -> M2)
fig, axes = plt.subplots(1, 3, figsize=(13, 4.2), dpi=300)
stages1 = ["M0\nStatic", "M1\nCalibrated EO", "M2\nCausal Recourse"]
colors1 = ["#64748b", "#0284c7", "#0f766e"]

axes[0].bar(stages1, m1["Post_Adaptation_AUC"], color=colors1, width=0.55)
axes[0].set_ylim(0.55, 0.75)
axes[0].set_title("Post-Adaptation ROC-AUC")
axes[0].set_ylabel("AUC")

axes[1].bar(stages1, m1["EO_Gap_Point"], color=colors1, width=0.55)
axes[1].set_title("Equalized Odds Gap (Lower = Fairer)")
axes[1].set_ylabel("EO Difference")

axes[2].bar(stages1, m1["Approval_Rate"], color=colors1, width=0.55)
axes[2].set_ylim(0.0, 1.0)
axes[2].set_title("Post-Adaptation Approval Rate")
axes[2].set_ylabel("Approval Share")

fig.suptitle("Module 1 (Origination): Strategic Adaptation & Causal Recourse (M0–M2)", fontweight="bold", y=1.02)
plt.tight_layout()
fig1_path = os.path.join(OUT_DIR, "fig1_module1_origination.png")
plt.savefig(fig1_path, bbox_inches="tight", dpi=300)
plt.close()

# Figure 2: Module 2 (Longitudinal Monitoring M0 -> M3a -> M3b -> M4)
fig, axes = plt.subplots(1, 3, figsize=(14, 4.2), dpi=300)
stages2 = ["M0\nStatic", "M3a\nUnbounded\nOverride", "M3b\nConformal\nBounded", "M4\nRL Distress\nIntervention"]
colors2 = ["#64748b", "#dc2626", "#2563eb", "#0f766e"]

axes[0].bar(stages2, m2["Subgroup_Flag_Disparity"], color=colors2, width=0.55)
axes[0].set_title("Officer Override Disparity")
axes[0].set_ylabel("Subgroup Flag Gap")

axes[1].bar(stages2, m2["Realized_Default_Rate"] * 100, color=colors2, width=0.55)
axes[1].set_title("Realized Monthly Default Rate (%)")
axes[1].set_ylabel("Default Rate (%)")

axes[2].bar(stages2, m2["Net_Social_Welfare"], color=colors2, width=0.55)
axes[2].set_ylim(0.60, 0.85)
axes[2].set_title("Net Borrower-Lender Welfare")
axes[2].set_ylabel("Expected Utility")

fig.suptitle("Module 2 (Longitudinal Monitoring): Bounded Oversight & RL Intervention (M3–M4)", fontweight="bold", y=1.02)
plt.tight_layout()
fig2_path = os.path.join(OUT_DIR, "fig2_module2_monitoring.png")
plt.savefig(fig2_path, bbox_inches="tight", dpi=300)
plt.close()

print(f"[SAVED] {fig1_path}")
print(f"[SAVED] {fig2_path}")

