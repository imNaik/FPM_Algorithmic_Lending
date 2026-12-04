"""
Option 4 (Essay 3): Supervisory Equilibrium, DLG Cap & Kill-Switch Grid Analysis.

Deterministically evaluates RE and LSP net payoffs, kill-switch activation,
and residual liability-cliff exposure across DLG caps, kill-switch thresholds,
and low-loss boundary, baseline M2, and stressed drift regimes
(zero synthetic data, zero RNG draws).

Output:
  - outputs/option4_killswitch_grid.csv
"""

import os
import pandas as pd

OUT_DIR = r"C:\Users\iamna\FPM_Algorithmic_Lending\outputs"
os.makedirs(OUT_DIR, exist_ok=True)


def evaluate_killswitch_grid():
    """Compute deterministic RE/LSP equilibrium and kill-switch metrics across regimes."""
    dlg_caps = [0.02, 0.05, 0.08]            # Contractual DLG / loss-sharing cap (5% aligns with RBI Digital Lending rules)
    kill_thresholds = [0.025, 0.050, 0.100]  # Governance risk index ceiling before kill-switch triggers
    regimes = [
        # (regime_name, base_loss_rate, base_eo_gap, lsp_service_fee)
        ("Low_Loss_Boundary", 0.0471, 0.0058, 0.0620),
        ("Baseline_M2", 0.0564, 0.0058, 0.0620),
        ("Stressed_Drift", 0.0850, 0.0320, 0.0620),
    ]

    effort_cost_coeff = 0.25
    killswitch_friction = 0.0030

    rows = []
    for regime_name, base_loss_rate, base_eo_gap, lsp_service_fee in regimes:
        # Deterministic governance risk score weighting compliance/fairness drift and loss exposure
        gov_risk_score = 0.60 * base_eo_gap + 0.40 * base_loss_rate

        for dlg_cap in dlg_caps:
            for kappa in kill_thresholds:
                kill_switch_active = int(gov_risk_score >= kappa)

                # Interior optimal governance effort balancing marginal loss/compliance mitigation vs. quadratic cost
                e_star = round(min(1.0, max(0.0, (dlg_cap + 0.02) / (2.0 * effort_cost_coeff))), 4)
                lsp_effort_cost = round(0.5 * effort_cost_coeff * (e_star ** 2), 6)

                # Effort reduces exposure; when kill-switch triggers, automated model routing is suspended/curtailed
                mitigation_factor = 1.0 - 0.15 * e_star - (0.18 if kill_switch_active else 0.0)
                eff_loss_rate = max(0.0, base_loss_rate * mitigation_factor)

                # Contractual DLG caps LSP loss absorption; any excess creates RE liability-cliff exposure
                lsp_absorbed_loss = min(eff_loss_rate, dlg_cap)
                re_cliff_exposure = max(0.0, eff_loss_rate - dlg_cap)

                lsp_net_payoff = round(lsp_service_fee - lsp_absorbed_loss - lsp_effort_cost, 6)
                re_net_payoff = round(
                    -(re_cliff_exposure + (killswitch_friction if kill_switch_active else 0.0)),
                    6,
                )

                rows.append({
                    "Regime": regime_name,
                    "DLG_Cap": dlg_cap,
                    "KillSwitch_Threshold_kappa": kappa,
                    "Gov_Risk_Score": round(gov_risk_score, 4),
                    "KillSwitch_Triggered": kill_switch_active,
                    "Optimal_Effort_e_star": e_star,
                    "LSP_Effort_Cost": lsp_effort_cost,
                    "Effective_Loss_Rate": round(eff_loss_rate, 4),
                    "LSP_Absorbed_Loss": round(lsp_absorbed_loss, 4),
                    "RE_Cliff_Exposure": round(re_cliff_exposure, 4),
                    "LSP_Net_Payoff": lsp_net_payoff,
                    "RE_Net_Payoff": re_net_payoff,
                })

    df = pd.DataFrame(rows)
    out_csv = os.path.join(OUT_DIR, "option4_killswitch_grid.csv")
    df.to_csv(out_csv, index=False)
    print("\n=== OPTION 4: DETERMINISTIC DLG CAP & KILL-SWITCH EQUILIBRIUM GRID ===")
    print(df.to_string(index=False))
    print(f"\n[SAVED] {out_csv}")


if __name__ == "__main__":
    evaluate_killswitch_grid()
