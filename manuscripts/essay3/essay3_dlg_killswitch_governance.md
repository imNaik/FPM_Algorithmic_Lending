# Supervisory Equilibrium, Default Loss Guarantee Caps, and Automated Kill-Switch Governance

## In Plain English (For All Readers)
When a bank or NBFC (a **Regulated Entity**, or **RE**) relies on a partner technology or lending firm (a **Lending Service Provider**, or **LSP**) to help score loans or monitor borrowers, responsibility and financial risk can easily get out of sync. Rules around Default Loss Guarantees (DLGs) limit how much loss a partner covers, while supervisory rules on model risk and high-risk AI still hold the bank or NBFC accountable if models drift, turn unfair, or fail under stress.

This paper examines a simple practical question: **How should a lender combine a loss-sharing cap (`DLG_Cap`) with an automatic "kill-switch" (`KillSwitch_Threshold_kappa`) that pauses or reins in risky automated decisions when early warning signs cross a set limit?**
- **When conditions are normal or mildly elevated** (`Low_Loss_Boundary` and `Baseline_M2`), normal lending continues smoothly without unnecessary disruptions.
- **When risk and fairness drift spike together** (`Stressed_Drift`), waiting too long to act lets losses spill onto the lender (`RE_Cliff_Exposure`), whereas a well-set automatic kill-switch steps in earlier to curb losses while avoiding constant false alarms.

### Quick Glossary for Non-Technical Readers
- **Governance Risk Score (`Gov_Risk_Score`):** A single summary score combining fairness/audit gap (`EO_Gap`) and baseline loan loss (`Base_Loss_Rate`)—think of it as a dashboard health index.
- **Kill-Switch Threshold (`kappa`):** The pre-set ceiling on that health index; if the score reaches or exceeds `kappa`, the kill-switch activates (`1`) to curb automated model routing.
- **Partner Effort (`e*`):** How much validation and risk-control effort the LSP puts in; higher loss-sharing caps encourage greater effort, up to a cost.
- **RE Cliff Exposure (`RE_Cliff_Exposure`):** The portion of loan losses that spills over onto the bank/NBFC once the partner's loss-sharing cap is reached.

### Regimes at a Glance
| Regime | What It Represents | Governance Risk Score | Typical Behavior Across Thresholds |
| :--- | :--- | :---: | :--- |
| `Low_Loss_Boundary` | Calm operating benchmark with low loss (`0.0471`) and low fairness gap (`0.0058`) | `0.0223` | Kill-switch stays off (`0`) across all tested limits; zero spillover loss at `5%` and `8%` caps. |
| `Baseline_M2` | Standard operating regime anchored to Essay 1 `M2` (`0.0564` loss, `0.0058` gap) | `0.0260` | Stays off at `0.050` and `0.100` limits; a very tight `0.025` limit triggers early with minor friction (`-0.0030`). |
| `Stressed_Drift` | Stress regime with higher losses (`0.0850`) and wider fairness/model drift (`0.0320`) | `0.0532` | A `0.050` limit activates the kill-switch and cuts lender cliff loss; a loose `0.100` limit leaves it off and lets spillover rise. |

---

## 1. Institutional & Regulatory Motivation
When a Regulated Entity (RE)—such as a commercial bank or non-banking financial company (NBFC)—outsources credit origination, underwriting analytics, or portfolio surveillance to a Lending Service Provider (LSP), legal accountability and financial risk exposure do not align automatically. Under the Reserve Bank of India's (RBI) digital lending framework, Default Loss Guarantees (DLGs) are capped at 5% of the loan portfolio with a 120-day invocation window and cannot be treated as regulatory capital relief, while the RE retains statutory responsibility to borrowers and supervisors. Similarly, under the RBI's *Guidance on Regulatory Principles for Model Risk Management, 2026* and the European Union *Artificial Intelligence Act* (Annex III high-risk credit systems), outsourcing scoring or monitoring models does not extinguish model-risk accountability; institutions must maintain independent validation, ongoing drift/fairness surveillance, human-in-command oversight, and pre-defined suspension or kill-switch protocols when risk thresholds are breached.

This institutional structure creates a two-sided governance problem: **liability cliffs and circuit-breaker design**. A statutory or contractual DLG cap bounds how much credit loss an LSP absorbs, leaving any excess loss exposure on the RE as a balance-sheet cliff. Conversely, relying solely on discretionary post-hoc disputes or delayed supervisory reviews can leave an RE exposed to silent model drift or fairness deterioration before corrective action occurs. An automated **kill-switch** triggered when a composite governance risk index (`Gov_Risk_Score`) reaches a pre-committed ceiling (`KillSwitch_Threshold_kappa`) provides an objective circuit breaker that curtails automated model routing and dampens loss propagation, at the cost of a deterministic operational friction penalty (`0.0030`) when activated.

## 2. Two-Stage Principal-Agent & Kill-Switch Model
We analyze a deterministic two-stage contracting and supervision game between an RE and an LSP over a standardized unit of credit exposure across three regimes (`Low_Loss_Boundary`, `Baseline_M2`, and `Stressed_Drift`), contractual loss-absorption caps (`DLG_Cap` in `{0.02, 0.05, 0.08}`), and kill-switch thresholds (`KillSwitch_Threshold_kappa` in `{0.025, 0.050, 0.100}`):

1. **Contractual & Supervisory Commitment:** The RE specifies a contractual loss-sharing ceiling (`DLG_Cap`) and a kill-switch threshold (`kappa`) evaluated against the deterministic governance risk index:
   `Gov_Risk_Score = 0.60 * EO_Gap + 0.40 * Base_Loss_Rate`
   The kill-switch activates (`KillSwitch_Triggered = 1`) if and only if `Gov_Risk_Score >= kappa`.
2. **Governance Effort & Kill-Switch Execution:** The LSP selects optimal governance effort `e*` in `[0, 1]` at convex cost `LSP_Effort_Cost = 0.5 * 0.25 * (e*)^2` against a service fee of `0.0620`. Effort attenuates portfolio loss by `0.15 * e*`, and activating the kill-switch provides an additional `0.18` loss attenuation while imposing a `0.0030` operational friction cost on the RE.
3. **Payoffs & Liability Cliff:** Given effective loss rate `Effective_Loss_Rate`, the LSP absorbs `min(eff_loss_rate, dlg_cap)` (`LSP_Absorbed_Loss`) plus effort cost, yielding:
   `LSP_Net_Payoff = 0.0620 - min(eff_loss_rate, dlg_cap) - 0.125 * (e*)^2`
   while the RE faces residual liability-cliff exposure `max(0, eff_loss_rate - dlg_cap)` (`RE_Cliff_Exposure`) plus kill-switch friction when triggered:
   `RE_Net_Payoff = -(max(0, eff_loss_rate - dlg_cap) + 0.0030 * KillSwitch_Triggered)`

## 3. Complete 27-Row Deterministic Equilibrium Grid (`outputs/option4_killswitch_grid.csv`)

| Regime | DLG_Cap | KillSwitch_Threshold_kappa | Gov_Risk_Score | KillSwitch_Triggered | Optimal_Effort_e_star | LSP_Effort_Cost | Effective_Loss_Rate | LSP_Absorbed_Loss | RE_Cliff_Exposure | LSP_Net_Payoff | RE_Net_Payoff |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Low_Loss_Boundary` | 0.02 | 0.025 | 0.0223 | 0 | 0.08 | 0.00080 | 0.0465 | 0.0200 | 0.0265 | 0.041200 | -0.026535 |
| `Low_Loss_Boundary` | 0.02 | 0.050 | 0.0223 | 0 | 0.08 | 0.00080 | 0.0465 | 0.0200 | 0.0265 | 0.041200 | -0.026535 |
| `Low_Loss_Boundary` | 0.02 | 0.100 | 0.0223 | 0 | 0.08 | 0.00080 | 0.0465 | 0.0200 | 0.0265 | 0.041200 | -0.026535 |
| `Low_Loss_Boundary` | 0.05 | 0.025 | 0.0223 | 0 | 0.14 | 0.00245 | 0.0461 | 0.0461 | 0.0000 | 0.013439 | -0.000000 |
| `Low_Loss_Boundary` | 0.05 | 0.050 | 0.0223 | 0 | 0.14 | 0.00245 | 0.0461 | 0.0461 | 0.0000 | 0.013439 | -0.000000 |
| `Low_Loss_Boundary` | 0.05 | 0.100 | 0.0223 | 0 | 0.14 | 0.00245 | 0.0461 | 0.0461 | 0.0000 | 0.013439 | -0.000000 |
| `Low_Loss_Boundary` | 0.08 | 0.025 | 0.0223 | 0 | 0.20 | 0.00500 | 0.0457 | 0.0457 | 0.0000 | 0.011313 | -0.000000 |
| `Low_Loss_Boundary` | 0.08 | 0.050 | 0.0223 | 0 | 0.20 | 0.00500 | 0.0457 | 0.0457 | 0.0000 | 0.011313 | -0.000000 |
| `Low_Loss_Boundary` | 0.08 | 0.100 | 0.0223 | 0 | 0.20 | 0.00500 | 0.0457 | 0.0457 | 0.0000 | 0.011313 | -0.000000 |
| `Baseline_M2` | 0.02 | 0.025 | 0.0260 | 1 | 0.08 | 0.00080 | 0.0456 | 0.0200 | 0.0256 | 0.041200 | -0.028571 |
| `Baseline_M2` | 0.02 | 0.050 | 0.0260 | 0 | 0.08 | 0.00080 | 0.0557 | 0.0200 | 0.0357 | 0.041200 | -0.035723 |
| `Baseline_M2` | 0.02 | 0.100 | 0.0260 | 0 | 0.08 | 0.00080 | 0.0557 | 0.0200 | 0.0357 | 0.041200 | -0.035723 |
| `Baseline_M2` | 0.05 | 0.025 | 0.0260 | 1 | 0.14 | 0.00245 | 0.0451 | 0.0451 | 0.0000 | 0.014486 | -0.003000 |
| `Baseline_M2` | 0.05 | 0.050 | 0.0260 | 0 | 0.14 | 0.00245 | 0.0552 | 0.0500 | 0.0052 | 0.009550 | -0.005216 |
| `Baseline_M2` | 0.05 | 0.100 | 0.0260 | 0 | 0.14 | 0.00245 | 0.0552 | 0.0500 | 0.0052 | 0.009550 | -0.005216 |
| `Baseline_M2` | 0.08 | 0.025 | 0.0260 | 1 | 0.20 | 0.00500 | 0.0446 | 0.0446 | 0.0000 | 0.012444 | -0.003000 |
| `Baseline_M2` | 0.08 | 0.050 | 0.0260 | 0 | 0.20 | 0.00500 | 0.0547 | 0.0547 | 0.0000 | 0.002292 | -0.000000 |
| `Baseline_M2` | 0.08 | 0.100 | 0.0260 | 0 | 0.20 | 0.00500 | 0.0547 | 0.0547 | 0.0000 | 0.002292 | -0.000000 |
| `Stressed_Drift` | 0.02 | 0.025 | 0.0532 | 1 | 0.08 | 0.00080 | 0.0687 | 0.0200 | 0.0487 | 0.041200 | -0.051680 |
| `Stressed_Drift` | 0.02 | 0.050 | 0.0532 | 1 | 0.08 | 0.00080 | 0.0687 | 0.0200 | 0.0487 | 0.041200 | -0.051680 |
| `Stressed_Drift` | 0.02 | 0.100 | 0.0532 | 0 | 0.08 | 0.00080 | 0.0840 | 0.0200 | 0.0640 | 0.041200 | -0.063980 |
| `Stressed_Drift` | 0.05 | 0.025 | 0.0532 | 1 | 0.14 | 0.00245 | 0.0679 | 0.0500 | 0.0179 | 0.009550 | -0.020915 |
| `Stressed_Drift` | 0.05 | 0.050 | 0.0532 | 1 | 0.14 | 0.00245 | 0.0679 | 0.0500 | 0.0179 | 0.009550 | -0.020915 |
| `Stressed_Drift` | 0.05 | 0.100 | 0.0532 | 0 | 0.14 | 0.00245 | 0.0832 | 0.0500 | 0.0332 | 0.009550 | -0.033215 |
| `Stressed_Drift` | 0.08 | 0.025 | 0.0532 | 1 | 0.20 | 0.00500 | 0.0672 | 0.0672 | 0.0000 | -0.010150 | -0.003000 |
| `Stressed_Drift` | 0.08 | 0.050 | 0.0532 | 1 | 0.20 | 0.00500 | 0.0672 | 0.0672 | 0.0000 | -0.010150 | -0.003000 |
| `Stressed_Drift` | 0.08 | 0.100 | 0.0532 | 0 | 0.20 | 0.00500 | 0.0825 | 0.0800 | 0.0025 | -0.023000 | -0.002450 |

## 4. Formal Economic Propositions

- **Proposition 1 (Monotonicity of Governance Effort in Loss-Sharing Cap):** Under interior effort choices, optimal governance effort `e*` increases weakly with `DLG_Cap`. Raising `DLG_Cap` from `0.02` to `0.05` and `0.08` increases `e*` from `0.08` to `0.14` and `0.20`, raising `LSP_Effort_Cost` from `0.00080` to `0.00245` and `0.00500` while lowering `Effective_Loss_Rate` by `0.0004` per step in `Low_Loss_Boundary` (`0.0465` -> `0.0461` -> `0.0457`) and in non-triggered `Baseline_M2` (`0.0557` -> `0.0552` -> `0.0547`).
- **Proposition 2 (Incomplete Cliff Elimination Under Capped DLGs):** A finite DLG cap eliminates RE cliff exposure only when effective portfolio losses do not exceed the cap. In `Low_Loss_Boundary` (`Gov_Risk_Score = 0.0223`, `KillSwitch_Triggered = 0`), `RE_Cliff_Exposure` is `0.0265` at `DLG_Cap = 0.02`, but drops to `0.0000` at `DLG_Cap = 0.05` (`Effective_Loss_Rate = 0.0461`) and `DLG_Cap = 0.08` (`Effective_Loss_Rate = 0.0457`). In `Stressed_Drift` with `kappa = 0.100` (kill-switch inactive), `RE_Cliff_Exposure` reaches `0.0640` at `DLG_Cap = 0.02`, `0.0332` at `DLG_Cap = 0.05`, and still `0.0025` at `DLG_Cap = 0.08` (`Effective_Loss_Rate = 0.0825`).
- **Proposition 3 (Threshold-Contingent Circuit-Breaker Dominance Under Drift):** When governance risk crosses a well-calibrated threshold `kappa` during stressed drift (`Gov_Risk_Score = 0.0532` vs. `kappa = 0.050`), activating the kill-switch reduces `Effective_Loss_Rate` and `RE_Cliff_Exposure` relative to an un-triggered regime (`kappa = 0.100`). At `DLG_Cap = 0.05`, switching from `kappa = 0.100` to `kappa = 0.050` reduces `Effective_Loss_Rate` from `0.0832` to `0.0679`, cuts `RE_Cliff_Exposure` from `0.0332` to `0.0179`, and improves `RE_Net_Payoff` from `-0.033215` to `-0.020915`.
- **Proposition 4 (Over-Sensitive Trigger Friction and LSP Participation Limits):** Setting `kappa` below baseline governance risk (`kappa = 0.025` when `Gov_Risk_Score = 0.0260` in `Baseline_M2`) triggers the kill-switch prematurely and imposes `-0.0030` suspension friction on the RE (`RE_Net_Payoff = -0.003000` vs. `-0.000000` at `DLG_Cap = 0.08` with `kappa` in `{0.050, 0.100}`). Simultaneously, pushing loss absorption onto the LSP under severe drift with a large cap (`Stressed_Drift`, `DLG_Cap = 0.08`) drives `LSP_Net_Payoff` negative (`-0.010150` with kill-switch active; `-0.023000` inactive), highlighting the participation boundary of loss-sharing contracts.

## 5. Policy & Regulatory Discussion
1. **Calibrating Kill-Switch Thresholds Beyond Normal Drift:** Supervisors and model-risk committees should set kill-switch ceilings (`kappa`) above normal operating noise (`Low_Loss_Boundary` at `0.0223` and `Baseline_M2` at `0.0260`) but below severe drift (`Stressed_Drift` at `0.0532`), such as `kappa = 0.050`. That prevents unnecessary operational disruption in normal regimes while triggering automated model containment when fairness and default drift compound.
2. **Pairing Statutory DLG Caps with Kill-Switches Rather Than Unbounded Loss Shifting:** Because statutory DLG caps limit credit guarantee recovery and uncapped loss shifting can render LSP participation non-viable under stress (`LSP_Net_Payoff < 0` in `Stressed_Drift` at `DLG_Cap = 0.08`), automated kill-switches serve as a complementary governance tool—curtailing risky model routing early (`-0.18` attenuation when triggered) rather than relying solely on ex-post loss recovery.
3. **Operationalizing RBI Model Risk Management (2026) and EU AI Act Oversight:** Translating `Gov_Risk_Score` into auditable pre-committed triggers—combining fairness/audit disparity (`EO_Gap`, bounded under privacy constraints) with portfolio loss and drift metrics—gives REs a transparent rule for model suspension, fallback routing, and human escalation aligned with model-risk governance and high-risk AI oversight.
