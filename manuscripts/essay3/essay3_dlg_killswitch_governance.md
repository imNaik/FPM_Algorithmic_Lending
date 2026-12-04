# Supervisory Equilibrium, Default Loss Guarantee Caps, and Automated Kill-Switch Governance

## 1. Institutional & Regulatory Motivation
When a Regulated Entity (RE)—such as a commercial bank or non-banking financial company (NBFC)—outsources credit origination, underwriting analytics, or portfolio surveillance to a Lending Service Provider (LSP), legal accountability and financial risk exposure do not align automatically. Under the Reserve Bank of India's digital lending framework, Default Loss Guarantees (DLGs) are capped at 5% of the loan portfolio with a 120-day invocation window and cannot be treated as regulatory capital relief, while the RE retains statutory responsibility to borrowers and supervisors. Similarly, under the RBI's *Guidance on Regulatory Principles for Model Risk Management, 2026* and the European Union *Artificial Intelligence Act* (Annex III high-risk credit systems), outsourcing scoring or monitoring models does not extinguish model-risk accountability; institutions must maintain independent validation, ongoing drift/fairness surveillance, human-in-command oversight, and pre-defined suspension or kill-switch protocols when risk thresholds are breached.

## 2. Two-Stage Principal-Agent & Kill-Switch Model
1. **Contractual & Supervisory Commitment:** The RE sets a loss-absorption ceiling (`DLG_Cap` in `{0.02, 0.05, 0.08}`) and a pre-committed kill-switch ceiling (`KillSwitch_Threshold_kappa` in `{0.025, 0.050, 0.100}`) evaluated against `Gov_Risk_Score = 0.60 * EO_Gap + 0.40 * Base_Loss_Rate`.
2. **Governance Effort & Kill-Switch Execution:** The LSP chooses effort `e*` at quadratic cost `0.5 * 0.25 * (e*)^2` against a service fee of `0.0620`. Effort attenuates portfolio loss by `0.15 * e*`, and triggering the kill-switch (`Gov_Risk_Score >= kappa`) adds `0.18` loss attenuation while imposing a `0.0030` operational friction cost on the RE.
3. **Payoffs & Liability Cliff:** The LSP absorbs `min(eff_loss_rate, dlg_cap)` plus effort cost, while the RE faces residual liability-cliff exposure `max(0, eff_loss_rate - dlg_cap)` plus any kill-switch friction.

## 3. Regimes Evaluated (`src/option4_killswitch_equilibrium.py`)
- `Low_Loss_Boundary` (`Base_Loss_Rate = 0.0471`, `EO_Gap = 0.0058`, `Gov_Risk_Score = 0.0223` — zero-trigger benchmark below `kappa = 0.025`).
- `Baseline_M2` (`Base_Loss_Rate = 0.0564`, `EO_Gap = 0.0058`, `Gov_Risk_Score = 0.0260` — anchored to Essay 1 `M2`).
- `Stressed_Drift` (`Base_Loss_Rate = 0.0850`, `EO_Gap = 0.0320`, `Gov_Risk_Score = 0.0532` — elevated default and fairness drift stress regime).
