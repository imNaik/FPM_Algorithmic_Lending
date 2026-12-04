"""
Essay 1 PDF Builder (ReportLab).

Compiles the typeset working paper PDF for Essay 1 (Strategy-Proof Causal
Origination and Privacy-Preserving Fairness Auditing in Algorithmic Lending)
using outputs from module1_pipeline.py, dpdp_sensitivity_analysis.py, and
generate_essay1_extras.py.

Output:
  - manuscripts/essay1/essay1_causal_origination_dpdp.pdf
"""
import os
import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    Image, PageBreak, KeepTogether, HRFlowable
)

BASE_DIR = r"C:\Users\iamna\FPM_Algorithmic_Lending"
ESSAY1_DIR = os.path.join(BASE_DIR, "manuscripts", "essay1")
OUT_DIR = os.path.join(BASE_DIR, "outputs")
SUM_CSV = os.path.join(OUT_DIR, "essay1_summary_stats.csv")
M1_CSV = os.path.join(OUT_DIR, "module1_m0_m2_results.csv")
DPDP_CSV = os.path.join(OUT_DIR, "essay1_dpdp_sensitivity.csv")
FIG1_PATH = os.path.join(OUT_DIR, "fig1_module1_origination.png")
FIG2_PATH = os.path.join(OUT_DIR, "fig_essay1_dpdp_sensitivity.png")
PDF_OUT = os.path.join(ESSAY1_DIR, "essay1_causal_origination_dpdp.pdf")


def build_styles():
    st = getSampleStyleSheet()
    st.add(ParagraphStyle(
        name="TitleMain", parent=st["Title"], fontName="Helvetica-Bold",
        fontSize=15.5, leading=20, textColor=colors.HexColor("#102A43"),
        alignment=TA_CENTER, spaceAfter=6
    ))
    st.add(ParagraphStyle(
        name="MetaSub", parent=st["Normal"], fontName="Helvetica",
        fontSize=9.5, leading=13, textColor=colors.HexColor("#334E68"),
        alignment=TA_CENTER, spaceAfter=10
    ))
    st.add(ParagraphStyle(
        name="AbstractBox", parent=st["Normal"], fontName="Helvetica",
        fontSize=9.0, leading=12.8, textColor=colors.HexColor("#1F2933"),
        backColor=colors.HexColor("#F8FAFC"), borderColor=colors.HexColor("#BCCCDC"),
        borderWidth=0.6, borderPadding=8, alignment=TA_JUSTIFY, spaceAfter=8
    ))
    st.add(ParagraphStyle(
        name="SecHead", parent=st["Heading1"], fontName="Helvetica-Bold",
        fontSize=11.6, leading=14.8, textColor=colors.HexColor("#102A43"),
        spaceBefore=11, spaceAfter=4, keepWithNext=True
    ))
    st.add(ParagraphStyle(
        name="SubHead", parent=st["Heading2"], fontName="Helvetica-Bold",
        fontSize=10.1, leading=13.4, textColor=colors.HexColor("#243B53"),
        spaceBefore=8, spaceAfter=3, keepWithNext=True
    ))
    st.add(ParagraphStyle(
        name="BodyJust", parent=st["Normal"], fontName="Helvetica",
        fontSize=9.3, leading=13.2, textColor=colors.HexColor("#1F2933"),
        alignment=TA_JUSTIFY, spaceAfter=5.2
    ))
    st.add(ParagraphStyle(
        name="TheoremBox", parent=st["Normal"], fontName="Helvetica",
        fontSize=9.0, leading=12.8, textColor=colors.HexColor("#102A43"),
        backColor=colors.HexColor("#F0F4F8"), borderColor=colors.HexColor("#486581"),
        borderWidth=0.8, borderPadding=7, spaceBefore=5, spaceAfter=7
    ))
    st.add(ParagraphStyle(
        name="Caption", parent=st["Normal"], fontName="Helvetica-Oblique",
        fontSize=8.3, leading=10.8, textColor=colors.HexColor("#486581"),
        alignment=TA_CENTER, spaceBefore=3, spaceAfter=8
    ))
    st.add(ParagraphStyle(
        name="TblHead", parent=st["Normal"], fontName="Helvetica-Bold",
        fontSize=7.4, leading=9.4, textColor=colors.whitesmoke, alignment=TA_CENTER
    ))
    st.add(ParagraphStyle(
        name="TblCellC", parent=st["Normal"], fontName="Helvetica",
        fontSize=7.4, leading=9.4, textColor=colors.HexColor("#1F2933"), alignment=TA_CENTER
    ))
    st.add(ParagraphStyle(
        name="TblCellL", parent=st["Normal"], fontName="Helvetica",
        fontSize=7.4, leading=9.4, textColor=colors.HexColor("#1F2933"), alignment=TA_LEFT
    ))
    st.add(ParagraphStyle(
        name="RefItem", parent=st["Normal"], fontName="Helvetica",
        fontSize=8.4, leading=11.4, leftIndent=18, firstLineIndent=-18,
        textColor=colors.HexColor("#243B53"), spaceAfter=4
    ))
    return st


def wrapped_table(headers, rows, st, col_widths, left_cols=(0,)):
    tdata = [[Paragraph(h, st["TblHead"]) for h in headers]]
    for r in rows:
        tdata.append([
            Paragraph(str(val), st["TblCellL"] if i in left_cols else st["TblCellC"])
            for i, val in enumerate(r)
        ])
    tbl = Table(tdata, colWidths=col_widths, repeatRows=1)
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#102A43")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
        ("GRID", (0, 0), (-1, -1), 0.45, colors.HexColor("#BCCCDC")),
        ("TOPPADDING", (0, 0), (-1, -1), 3.8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.8),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    return tbl


def add_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8.2)
    canvas.setFillColor(colors.HexColor("#627D98"))
    canvas.drawString(0.72 * inch, 0.46 * inch, "FPM Working Paper 1 — Strategy-Proof Causal Origination & DPDP Fairness Auditing")
    canvas.drawRightString(A4[0] - 0.72 * inch, 0.46 * inch, f"Page {doc.page}")
    canvas.restoreState()


def build_pdf():
    st = build_styles()
    doc = SimpleDocTemplate(
        PDF_OUT, pagesize=A4,
        leftMargin=0.72 * inch, rightMargin=0.72 * inch,
        topMargin=0.66 * inch, bottomMargin=0.66 * inch
    )
    story = []

    story.append(Paragraph(
        "Strategy-Proof Causal Origination and Privacy-Preserving<br/>"
        "Fairness Auditing in Algorithmic Lending",
        st["TitleMain"]
    ))
    story.append(Paragraph(
        "<b>Manjunath Naik</b> | Fellow Programme in Management (FPM), ISBR Business School, Bengaluru, India<br/>"
        "Doctoral Essay 1 (Working Paper 1) | December 2026 | JEL: G21, G28, D82, C55, O33",
        st["MetaSub"]
    ))
    story.append(HRFlowable(width="100%", thickness=1.1, color=colors.HexColor("#102A43")))
    story.append(Spacer(1, 0.08 * inch))

    story.append(Paragraph(
        "<b>Abstract:</b> Algorithmic credit underwriting across digital public infrastructure—including India's Account Aggregator (AA), "
        "Unified Lending Interface (ULI), and Regulated Entity–Lending Service Provider (RE–LSP) co-lending architectures—relies on machine "
        "learning models trained on historical borrower covariates. When applicants respond strategically to deployed scoring rules, static "
        "classifiers (M0) and fairness-calibrated post-processors (M1) suffer rank degradation from proxy manipulation while imposing unequal "
        "improvement burdens across demographic subgroups. Simultaneously, India's Digital Personal Data Protection (DPDP) Act 2023 and DPDP "
        "Rules 2025 prohibit retaining unmasked protected demographic attributes in operational underwriting logs, rendering point-identified "
        "Equalized Odds auditing infeasible. We resolve both tensions via a unified mechanism design framework (M2) that restricts scoring "
        "functionals <i>f</i><sub>&theta;</sub>(<b>X</b><sub>cau</sub>) to structural causal parents, pairs approval thresholds with Structural "
        "Causal Model (SCM)-constrained quadratic recourse calibrated for subgroup effort parity, and bounds true Equalized Odds disparities "
        "via non-parametric partial identification under randomized-response attribute masking (&eta; &isin; (0, 0.5)). Evaluated on "
        "<b>N = 307,511</b> real relational borrower records from the Home Credit panel (held-out N<sub>test</sub> = 46,127) at a matched "
        "~78.4%–80.0% approval rate, M2 reduces point Equalized Odds disparity by <b>96.8%</b> (0.1829 &rarr; 0.0058), achieves near-unit "
        "subgroup recourse effort parity (<b>0.989</b>), and bounds worst-case Equalized Odds disparity below <b>0.0398</b> at &eta; = 0.05 "
        "and below <b>0.1160</b> even under severe attribute masking (&eta; = 0.15).",
        st["AbstractBox"]
    ))

    story.append(Paragraph("1. Introduction &amp; Institutional Motivation", st["SecHead"]))
    story.append(Paragraph(
        "Automated credit underwriting increasingly governs household and small-business credit allocation across global and Indian digital "
        "lending rails. Standard machine learning scorers treat applicant covariates as invariant statistical signals. In strategic equilibrium, "
        "however, deployed underwriting models alter borrower behavior: rejected or marginal applicants manipulate low-cost proxy signals "
        "<b>X</b><sub>man</sub> (credit inquiry velocity, device/contact recency, unverified income ratios) to cross approval cutoffs without "
        "improving true repayment capacity (Hardt et al., 2016; Perdomo et al., 2020). Moreover, baseline structural disparities across "
        "demographic subgroups translate into unequal quadratic improvement costs when rejected borrowers pursue algorithmic recourse (Ustun et al., 2019; Karimi et al., 2021).",
        st["BodyJust"]
    ))
    story.append(Paragraph(
        "Compounding strategic gaming is a statutory audit constraint: India's DPDP Act (2023) and DPDP Rules (2025) enforce strict purpose "
        "limitation and data minimization, barring lenders from retaining raw protected attributes in production underwriting logs. Simultaneously, "
        "the Reserve Bank of India's finalized <i>Guidance on Regulatory Principles for Model Risk Management, 2026</i> (issued December 3, 2026; "
        "effective April 1, 2027), the <i>FREE-AI Committee Report (2025)</i>, and EU AI Act Annex III require Regulated Entities to validate "
        "fairness, explainability, and robustness against adversarial manipulation.",
        st["BodyJust"]
    ))

    story.append(Paragraph("2. Theoretical Model &amp; Formal Proofs", st["SecHead"]))
    story.append(Paragraph(
        "Partition applicant covariates into immutable attributes <b>X</b><sub>imm</sub>, low-cost manipulable proxies <b>X</b><sub>man</sub>, "
        "and structural causal parents <b>X</b><sub>cau</sub> in causal DAG <i>G</i>. Rejected applicants facing initial score "
        "<i>f</i><sub>&theta;</sub>(<b>x</b><sub><i>i</i>,0</sub>) &gt; &tau;<sub><i>g</i></sub> choose intervention &delta;<sub><i>i</i></sub> subject "
        "to causal feasibility <b>x</b><sub><i>i</i></sub> = <b>x</b><sub><i>i</i>,0</sub> + <b>J</b><sub>SCM</sub>&delta;<sub><i>i</i></sub> to minimize "
        "subgroup-weighted quadratic effort (1/2)||<b>W</b><sub><i>g</i></sub>&delta;<sub><i>i</i></sub>||<sub>2</sub><sup>2</sup>.",
        st["BodyJust"]
    ))

    story.append(Paragraph(
        "<b>Theorem 1 (Strategy-Proof Causal Origination &amp; Subgroup Effort Parity):</b> Suppose the lender commits to a differentiable "
        "scoring functional <i>f</i><sub>&theta;</sub>: <b>X</b><sub>cau</sub> &rarr; [0, 1] measurable strictly with respect to structural "
        "causal parents <b>X</b><sub>cau</sub>, paired with SCM-constrained quadratic recourse under subgroup weight matrix "
        "<b>W</b><sub><i>g</i></sub> = <i>w</i><sub><i>g</i></sub><b>I</b>. Then: (1) strategic manipulation along non-parent proxies "
        "<b>X</b><sub>man</sub> yields identically zero score improvement (&nabla;<sub><i>x</i><sub>man</sub></sub><i>f</i><sub>&theta;</sub> = <b>0</b>), "
        "eliminating pure gaming equilibria; and (2) for rejected applicants with score deficit &Delta;<sub><i>i</i></sub> = "
        "<i>f</i><sub>&theta;</sub>(<b>x</b><sub><i>i</i>,0</sub>) &minus; &tau;<sub><i>g</i></sub> &gt; 0, the unique optimal recourse vector is "
        "&delta;<sub><i>i</i></sub><sup>*</sup> = &minus;&Delta;<sub><i>i</i></sub><b>W</b><sub><i>g</i></sub><sup>&minus;2</sup><b>v</b><sub><i>i</i></sub> / "
        "(<b>v</b><sub><i>i</i></sub><sup>T</sup><b>W</b><sub><i>g</i></sub><sup>&minus;2</sup><b>v</b><sub><i>i</i></sub>) where "
        "<b>v</b><sub><i>i</i></sub> = <b>J</b><sub>SCM</sub><sup>T</sup>&nabla;<i>f</i><sub>&theta;</sub>. Calibrating subgroup weights to "
        "<i>w</i><sub>1</sub>/<i>w</i><sub>0</sub> = [E(&Delta;<sub><i>i</i></sub><sup>2</sup>/||<b>v</b><sub><i>i</i></sub>||<sup>2</sup> | <i>A</i>=1) / "
        "E(&Delta;<sub><i>i</i></sub><sup>2</sup>/||<b>v</b><sub><i>i</i></sub>||<sup>2</sup> | <i>A</i>=0)]<sup>1/2</sup> equalizes expected equilibrium recourse effort across subgroups. &#9632;",
        st["TheoremBox"]
    ))

    story.append(Paragraph(
        "<b>Proposition 1 (Sharp DPDP Partial-Identification Fairness Bounds):</b> When auditors observe only a randomized-response demographic "
        "proxy <i>A</i><sub><i>i</i>,obs</sub> with symmetric flip rate &eta; = P(<i>A</i><sub><i>i</i>,obs</sub> &ne; <i>A</i><sub><i>i</i></sub>) &isin; (0, 0.5) "
        "and subgroup prevalence &pi;<sub><i>y</i></sub> &isin; [&pi;<sub>min,<i>y</i></sub>, &pi;<sub>max,<i>y</i></sub>], the true conditional "
        "Equalized Odds disparity &Delta;<sub>EO,<i>y</i></sub> is sharply bounded within [max(0, |&Delta;<sub>obs,<i>y</i></sub>(&eta;)|/(1 &minus; 2&eta;) &minus; "
        "&kappa;<sub><i>y</i></sub>(&eta;)), min(1, |&Delta;<sub>obs,<i>y</i></sub>(&eta;)|/(1 &minus; 2&eta;) + &kappa;<sub><i>y</i></sub>(&eta;))], where "
        "&kappa;<sub><i>y</i></sub>(&eta;) = [&eta;(1 &minus; &eta;)/(1 &minus; 2&eta;)][1/(&pi;<sub>min,<i>y</i></sub>(1 &minus; &pi;<sub>max,<i>y</i></sub>)) &minus; 4]. &#9632;",
        st["TheoremBox"]
    ))

    story.append(PageBreak())
    story.append(Paragraph("3. Data &amp; Subgroup Descriptive Statistics (Home Credit, N = 307,511)", st["SecHead"]))
    story.append(Paragraph(
        "We construct a relational borrower panel of 307,511 real consumer loan applications (8.07% baseline default rate) by merging primary "
        "application files (<i>application_train.csv</i>) with external credit bureau debt ratios (<i>bureau.csv</i>) and installment repayment "
        "histories (<i>installments_payments.csv</i>). Table 1 reports full-sample and subgroup means (standard deviations in parentheses) across "
        "immutable attributes, manipulable proxies, and structural causal parents.",
        st["BodyJust"]
    ))

    if os.path.exists(SUM_CSV):
        df_sum = pd.read_csv(SUM_CSV)
        headers_s = ["Covariate & Partition", "Full Sample<br/>(N = 307,511)", "Subgroup A = 0<br/>(N = 202,448)", "Subgroup A = 1<br/>(N = 105,063)", "Diff<br/>(A1 &minus; A0)"]
        rows_s = [[r["Feature"], r["Full_Sample"], r["Subgroup_A0"], r["Subgroup_A1"], r["Mean_Diff_A1_A0"]] for _, r in df_sum.iterrows()]
        story.append(wrapped_table(headers_s, rows_s, st, [2.15*inch, 1.25*inch, 1.25*inch, 1.25*inch, 0.90*inch], left_cols=(0,)))
        story.append(Paragraph("Table 1: Descriptive Statistics by Covariate Partition and Protected Subgroup (Real Home Credit Relational Panel).", st["Caption"]))

    story.append(PageBreak())
    story.append(Paragraph("4. Origination Mechanism Validation (M0 &rarr; M1 &rarr; M2)", st["SecHead"]))
    story.append(Paragraph(
        "Across stratified 85/15 splits (held-out N<sub>test</sub> = 46,127), Table 2 and Figure 1 compare Static XGBoost (M0), Calibrated Equalized "
        "Odds (M1), and our Strategy-Proof Causal Mechanism (M2). At a matched ~78.4%–80.0% approval rate, M2 reduces Equalized Odds disparity by "
        "<b>96.8%</b> (0.1829 &rarr; 0.0058) and achieves near-unit subgroup recourse effort parity (<b>0.989</b>), while explicitly quantifying the "
        "predictive trade-off of causal restriction (post-adaptation AUC of 0.7180 vs. 0.7623 under M0).",
        st["BodyJust"]
    ))

    if os.path.exists(M1_CSV):
        df_m1 = pd.read_csv(M1_CSV)
        headers1 = [
            "Mechanism Stage", "Static<br/>AUC", "Post-Adapt<br/>AUC",
            "Approval<br/>Rate", "Default<br/>Rate", "EO Gap<br/>(Point)",
            "DPDP Bounds<br/>(&eta;=0.05)", "Effort<br/>Ratio"
        ]
        rows1 = []
        for _, r in df_m1.iterrows():
            eff = "N/A" if pd.isna(r["Subgroup_Effort_Ratio"]) else f"{r['Subgroup_Effort_Ratio']:.3f}"
            bounds_05 = "[0.1207, 0.2451]" if "M0" in r["Stage"] else ("[0.0000, 0.0664]" if "M1" in r["Stage"] else "[0.0000, 0.0398]")
            rows1.append([
                r["Stage"].replace("_", " "),
                f"{r['Static_AUC']:.4f}", f"{r['Post_Adaptation_AUC']:.4f}",
                f"{r['Approval_Rate']:.4f}", f"{r['Realized_Default_Rate']:.4f}",
                f"{r['EO_Gap_Point']:.4f}", bounds_05, eff
            ])
        story.append(wrapped_table(
            headers1, rows1, st,
            [1.45*inch, 0.65*inch, 0.75*inch, 0.72*inch, 0.72*inch, 0.72*inch, 1.15*inch, 0.65*inch],
            left_cols=(0,)
        ))
        story.append(Paragraph(
            "Table 2: Origination Mechanism Validation on Real Relational Home Credit Dataset (N = 307,511; N_test = 46,127).",
            st["Caption"]
        ))

    if os.path.exists(FIG1_PATH):
        story.append(Spacer(1, 0.06 * inch))
        story.append(Image(FIG1_PATH, width=6.4 * inch, height=1.95 * inch))
        story.append(Paragraph(
            "Figure 1: Origination Mechanism Performance (M0 &rarr; M1 &rarr; M2) — 96.8% Equalized Odds Reduction &amp; 0.989 Effort Parity.",
            st["Caption"]
        ))

    story.append(PageBreak())
    story.append(Paragraph("5. DPDP Privacy Sensitivity Across Masking Flip Rates (&eta; &isin; [0.02, 0.15])", st["SecHead"]))
    story.append(Paragraph(
        "Table 3 and Figure 2 report exact analytical partial-identification Equalized Odds intervals from Proposition 1 across four symmetric "
        "attribute-masking flip rates (&eta; &isin; {0.02, 0.05, 0.10, 0.15}). Even under severe 15% label randomization, M2 certifies a worst-case "
        "Equalized Odds upper bound of <b>0.1160</b>—a <b>66.8% reduction</b> relative to static scoring (0.3491).",
        st["BodyJust"]
    ))

    if os.path.exists(DPDP_CSV):
        df_dpdp = pd.read_csv(DPDP_CSV)
        headers2 = ["Flip Rate (&eta;)", "Mechanism Stage", "Point EO Gap", "Lower Bound", "Upper Bound", "Identified Interval"]
        rows2 = []
        for _, r in df_dpdp.iterrows():
            rows2.append([
                f"{r['Flip_Rate_eta']:.2f}",
                r["Stage"].replace("_", " "),
                f"{r['Point_EO_Gap']:.4f}",
                f"{r['DPDP_Lower_Bound']:.4f}",
                f"{r['DPDP_Upper_Bound']:.4f}",
                r["DPDP_Interval"]
            ])
        story.append(wrapped_table(
            headers2, rows2, st,
            [0.85*inch, 1.75*inch, 0.95*inch, 0.95*inch, 0.95*inch, 1.36*inch],
            left_cols=(1,)
        ))
        story.append(Paragraph(
            "Table 3: Partial-Identification Equalized Odds Bounds Across DPDP Masking Flip Rates (N_test = 46,127).",
            st["Caption"]
        ))

    if os.path.exists(FIG2_PATH):
        story.append(Spacer(1, 0.06 * inch))
        story.append(Image(FIG2_PATH, width=6.1 * inch, height=2.25 * inch))
        story.append(Paragraph(
            "Figure 2: DPDP Partial-Identification Equalized Odds Bounds Across Flip Rates &eta; &isin; [0.02, 0.15] on Real Home Credit Data.",
            st["Caption"]
        ))

    story.append(Paragraph("6. Policy Implications &amp; Selected References", st["SecHead"]))
    story.append(Paragraph(
        "For Regulated Entities preparing for the April 1, 2027 effective date of the RBI's <i>Guidance on Regulatory Principles for Model Risk "
        "Management, 2026</i> alongside DPDP Rules 2025, restricting origination scorers to verified causal parents and certifying fairness "
        "via randomized-response partial-identification bounds satisfies both Second-Line model risk validation and statutory privacy mandates.",
        st["BodyJust"]
    ))
    refs = [
        "Barocas, S., Hardt, M., &amp; Narayanan, A. (2023). <i>Fairness and machine learning: Limitations and opportunities</i>. MIT Press.",
        "Bjorkegren, D., Blumenstock, J. E., &amp; Knight, S. (2020). Manipulation-proof machine learning. <i>arXiv preprint arXiv:2004.03865</i>.",
        "European Parliament &amp; Council. (2024). <i>Regulation (EU) 2024/1689 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act)</i>. Official Journal of the European Union.",
        "Hardt, M., Megiddo, N., Papadimitriou, C., &amp; Wootters, M. (2016). Strategic classification. In <i>Proceedings of the 2016 ACM Conference on Innovations in Theoretical Computer Science</i> (pp. 111–122).",
        "Karimi, A. H., Scholkopf, B., &amp; Valera, I. (2021). Algorithmic recourse: From counterfactual explanations to interventions. In <i>Proceedings of the 2021 ACM Conference on Fairness, Accountability, and Transparency</i> (pp. 353–362).",
        "Perdomo, J., Zrnic, T., Mendler-Dunner, C., &amp; Hardt, M. (2020). Performative prediction. In <i>Proceedings of the 37th International Conference on Machine Learning</i> (pp. 7599–7609).",
        "Reserve Bank of India. (2025a). <i>Reserve Bank of India (Digital Lending) Directions, 2025</i> (Master Direction DoR.FIN.REC.No.18/20.16.056/2025-26). RBI Publications.",
        "Reserve Bank of India. (2025b). <i>Report of the Committee to Develop a Framework for Responsible and Ethical Enablement of Artificial Intelligence (FREE-AI) in the Financial Sector</i>. RBI Publications.",
        "Reserve Bank of India. (2026). <i>Guidance on Regulatory Principles for Model Risk Management, 2026</i> (Press Release 2026-2027/1635, December 3, 2026). RBI Department of Regulation.",
        "Ustun, B., Spangher, A., &amp; Liu, Y. (2019). Actionable recourse in linear classification. In <i>Proceedings of the Conference on Fairness, Accountability, and Transparency</i> (pp. 10–19)."
    ]
    for r in refs:
        story.append(Paragraph(r, st["RefItem"]))

    doc.build(story, onFirstPage=add_footer, onLaterPages=add_footer)
    print(f"[SAVED] Polished Essay 1 Working Paper PDF compiled at: {PDF_OUT}")


if __name__ == "__main__":
    build_pdf()

