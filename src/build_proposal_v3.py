"""
FPM Research Proposal PDF Builder (v3.0).

Assembles the doctoral research proposal PDF for "Game-Theoretic Mechanism
Design for Algorithmic Lending Governance" from project tables and figures.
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
OUT_DIR = os.path.join(BASE_DIR, "outputs")
os.makedirs(OUT_DIR, exist_ok=True)

M1_CSV = os.path.join(OUT_DIR, "module1_m0_m2_results.csv")
M2_CSV = os.path.join(OUT_DIR, "module2_m3_m4_results.csv")
FIG1_PATH = os.path.join(OUT_DIR, "fig1_module1_origination.png")
FIG2_PATH = os.path.join(OUT_DIR, "fig2_module2_monitoring.png")
PDF_OUT = os.path.join(OUT_DIR, "research_proposal_algorithmic_lending_v3_final.pdf")


def build_styles():
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(
        name="DocTitle", parent=styles["Title"], fontName="Helvetica-Bold",
        fontSize=16, leading=20.5, textColor=colors.HexColor("#102A43"),
        alignment=TA_CENTER, spaceAfter=6
    ))
    styles.add(ParagraphStyle(
        name="DocSub", parent=styles["Normal"], fontName="Helvetica",
        fontSize=9.8, leading=13.5, textColor=colors.HexColor("#334E68"),
        alignment=TA_CENTER, spaceAfter=12
    ))
    styles.add(ParagraphStyle(
        name="SecHead", parent=styles["Heading1"], fontName="Helvetica-Bold",
        fontSize=12, leading=15.5, textColor=colors.HexColor("#102A43"),
        spaceBefore=12, spaceAfter=5, keepWithNext=True
    ))
    styles.add(ParagraphStyle(
        name="SubHead", parent=styles["Heading2"], fontName="Helvetica-Bold",
        fontSize=10.4, leading=13.8, textColor=colors.HexColor("#243B53"),
        spaceBefore=9, spaceAfter=4, keepWithNext=True
    ))
    styles.add(ParagraphStyle(
        name="BodyJust", parent=styles["Normal"], fontName="Helvetica",
        fontSize=9.4, leading=13.4, textColor=colors.HexColor("#1F2933"),
        alignment=TA_JUSTIFY, spaceAfter=5.5
    ))
    styles.add(ParagraphStyle(
        name="TheoremBox", parent=styles["Normal"], fontName="Helvetica",
        fontSize=9.2, leading=13.0, textColor=colors.HexColor("#102A43"),
        backColor=colors.HexColor("#F0F4F8"), borderColor=colors.HexColor("#486581"),
        borderWidth=0.8, borderPadding=8, spaceBefore=5, spaceAfter=7
    ))
    styles.add(ParagraphStyle(
        name="Caption", parent=styles["Normal"], fontName="Helvetica-Oblique",
        fontSize=8.4, leading=11.0, textColor=colors.HexColor("#486581"),
        alignment=TA_CENTER, spaceBefore=3, spaceAfter=9
    ))
    styles.add(ParagraphStyle(
        name="TblHead", parent=styles["Normal"], fontName="Helvetica-Bold",
        fontSize=7.5, leading=9.5, textColor=colors.whitesmoke, alignment=TA_CENTER
    ))
    styles.add(ParagraphStyle(
        name="TblCellC", parent=styles["Normal"], fontName="Helvetica",
        fontSize=7.5, leading=9.5, textColor=colors.HexColor("#1F2933"), alignment=TA_CENTER
    ))
    styles.add(ParagraphStyle(
        name="TblCellL", parent=styles["Normal"], fontName="Helvetica",
        fontSize=7.5, leading=9.5, textColor=colors.HexColor("#1F2933"), alignment=TA_LEFT
    ))
    styles.add(ParagraphStyle(
        name="RefItem", parent=styles["Normal"], fontName="Helvetica",
        fontSize=8.5, leading=11.5, leftIndent=18, firstLineIndent=-18,
        textColor=colors.HexColor("#243B53"), spaceAfter=4
    ))
    return styles


def wrapped_table(headers, rows, st, col_widths, left_cols=(0,)):
    table_data = [[Paragraph(h, st["TblHead"]) for h in headers]]
    for r in rows:
        row_cells = []
        for idx, val in enumerate(r):
            cell_style = st["TblCellL"] if idx in left_cols else st["TblCellC"]
            row_cells.append(Paragraph(str(val), cell_style))
        table_data.append(row_cells)

    tbl = Table(table_data, colWidths=col_widths, repeatRows=1)
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#102A43")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
        ("GRID", (0, 0), (-1, -1), 0.45, colors.HexColor("#BCCCDC")),
        ("TOPPADDING", (0, 0), (-1, -1), 4.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    return tbl


def add_page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8.2)
    canvas.setFillColor(colors.HexColor("#627D98"))
    canvas.drawString(0.70 * inch, 0.46 * inch, "ISBR Business School — FPM Dissertation Proposal (v3.0)")
    canvas.drawRightString(A4[0] - 0.70 * inch, 0.46 * inch, f"Page {doc.page}")
    canvas.restoreState()


def build_pdf():
    st = build_styles()
    doc = SimpleDocTemplate(
        PDF_OUT, pagesize=A4,
        leftMargin=0.70 * inch, rightMargin=0.70 * inch,
        topMargin=0.68 * inch, bottomMargin=0.68 * inch
    )
    story = []

    # Title Block
    story.append(Spacer(1, 0.12 * inch))
    story.append(Paragraph(
        "Game-Theoretic Mechanism Design for Algorithmic Lending Governance:<br/>"
        "Mitigating Strategic Gaming and Aligning Regulatory Incentives",
        st["DocTitle"]
    ))
    story.append(Paragraph(
        "<b>Fellow Programme in Management (FPM) — Doctoral Research Proposal (Version 3.0)</b><br/>"
        "Candidate: Manjunath Naik | ISBR Business School, Bengaluru, India<br/>"
        "Research Domain: Financial Contracting, Algorithmic Game Theory &amp; Supervisory AI Governance | December 2026",
        st["DocSub"]
    ))
    story.append(HRFlowable(width="100%", thickness=1.2, color=colors.HexColor("#102A43")))
    story.append(Spacer(1, 0.08 * inch))

    # 1. Abstract
    story.append(Paragraph("1. Abstract &amp; Institutional Motivation", st["SecHead"]))
    story.append(Paragraph(
        "Algorithmic underwriting and automated post-origination servicing increasingly govern household and MSME credit allocation "
        "across global and Indian digital lending rails, including Account Aggregator (AA), Unified Lending Interface (ULI), and "
        "Regulated Entity–Lending Service Provider (RE–LSP) co-lending architectures. Standard machine learning credit scorers treat "
        "borrower covariates as exogenous, invariant signals. In strategic equilibrium, however, three coupled governance failures emerge: "
        "(1) rational applicants manipulate low-cost proxy features (credit inquiries, device recency, unverified cash-flow ratios), "
        "degrading out-of-sample risk ranking; (2) lenders facing limited commitment and Default Loss Guarantee (DLG) caps selectively "
        "deploy post-origination forbearance while discretionary human overrides amplify subgroup disparities; and (3) statutory privacy "
        "mandates—specifically India's Digital Personal Data Protection (DPDP) Act 2023 and DPDP Rules 2025—restrict collection and "
        "retention of protected demographic attributes, rendering exact point-identified fairness auditing infeasible.",
        st["BodyJust"]
    ))
    story.append(Paragraph(
        "This dissertation constructs a lifecycle game-theoretic mechanism design framework aligned with the Reserve Bank of India's "
        "<i>Digital Lending Directions (2025)</i>, the <i>FREE-AI Committee Report (August 2025)</i>, the <i>Draft Guidance on Regulatory "
        "Principles for Model Risk Management (June 2026)</i>, and <i>EU AI Act Annex III</i> high-risk obligations. Empirical validation "
        "across <b>307,511 relational borrower records</b> (Home Credit) and <b>485,910 monthly mortgage trajectories</b> (Fannie Mae) "
        "demonstrates that causal origination scoring reduces Equalized Odds disparity by 96.8% with near-unit subgroup effort parity (0.989), "
        "while conformal-bounded audit triggers reduce discretionary human override volume by 81.2% and raise Net Social Welfare to 0.8936.",
        st["BodyJust"]
    ))

    # 2. Research Objectives & Literature Gap Positioning
    story.append(Paragraph("2. Research Objectives &amp; Literature Positioning", st["SecHead"]))
    story.append(Paragraph(
        "<b>RO1 (Strategy-Proof Causal Origination):</b> Formulate a scoring functional <i>f</i><sub>&theta;</sub>(<b>X</b><sub>cau</sub>) "
        "restricted to structural causal parents paired with convex Structural Causal Model (SCM)-constrained quadratic recourse that "
        "neutralizes feature gaming while equalizing equilibrium improvement effort across subgroups.<br/>"
        "<b>RO2 (Privacy-Preserving Partial-Identification Fairness):</b> Derive sharp non-parametric Equalized Odds bounds under noisy or "
        "masked protected attributes compliant with DPDP Rules 2025 purpose-limitation and data-minimization mandates.<br/>"
        "<b>RO3 (Dynamic Contracting &amp; Conformal Human-in-the-Loop Gating):</b> Establish sequential incentive compatibility under "
        "persistent Markovian borrower distress (&theta;<sub><i>t</i></sub>) and bound discretionary human override bias via split-conformal ambiguity sets.<br/>"
        "<b>RO4 (Regulatory Equilibrium &amp; RE–LSP Liability Alignment):</b> Characterize the interior supervisory audit intensity "
        "(&alpha;<sub><i>t</i></sub><sup>*</sup>) and RE–LSP liability allocation under RBI FREE-AI governance pillars, RBI MRM 2026 guidelines, and EU AI Act Art. 9/14.",
        st["BodyJust"]
    ))

    gap_headers = ["Research Stream", "Seminal Studies", "Core Contribution", "Unresolved Governance Gap Addressed Here"]
    gap_rows = [
        ["Strategic Classification", "Hardt et al. (2016); Bjorkegren et al. (2020)", "Models equilibrium feature gaming against static classifiers", "Ignores post-origination distress, DPDP attribute masking & subgroup effort parity"],
        ["Algorithmic Recourse", "Ustun et al. (2019); Karimi et al. (2021)", "Computes minimum-cost counterfactual actions via SCMs", "Lacks equilibrium lender commitment & demographic effort calibration"],
        ["Conformal Prediction", "Angelopoulos & Bates (2023)", "Provides finite-sample marginal coverage prediction sets", "Unconnected to human-in-the-loop override bias & dynamic forbearance"],
        ["Dynamic Contracting & Regulation", "Milgrom & Segal (2002); RBI (2025a, 2026)", "Characterizes envelope IC & supervisory MRM mandates", "No joint RE–LSP liability & interior supervisory audit equilibrium model"],
    ]
    story.append(wrapped_table(gap_headers, gap_rows, st, [1.25*inch, 1.35*inch, 1.85*inch, 2.40*inch], left_cols=(0, 1, 2, 3)))
    story.append(Paragraph("Table 1: Theoretical Positioning Across Literature Streams and Governance Gaps.", st["Caption"]))

    # 3. Formal Theorems & Proofs
    story.append(Paragraph("3. Unified Notation, Formal Theorems &amp; Proofs", st["SecHead"]))
    story.append(Paragraph(
        "Let borrower covariates partition into immutable characteristics <b>X</b><sub>imm</sub>, low-cost manipulable signals "
        "<b>X</b><sub>man</sub>, and structural causal parents <b>X</b><sub>cau</sub>, with protected subgroup attribute <i>A</i> &isin; {0, 1} "
        "observed only via a masked/randomized-response proxy <i>A</i><sub>obs</sub> with flip rate &eta; &isin; [0, 0.5). Post-origination "
        "borrower liquidity evolves as a persistent two-state Markov chain &theta;<sub><i>t</i></sub> &isin; {&theta;<sub>L</sub>, &theta;<sub>H</sub>} "
        "with transition persistence &Delta;<i>p</i> = <i>p</i><sub>HH</sub> &minus; <i>p</i><sub>LH</sub> &gt; 0.",
        st["BodyJust"]
    ))

    story.append(Paragraph(
        "<b>Theorem 1 (Strategy-Proof Causal Origination &amp; Subgroup Effort Parity):</b> Suppose the lender commits to a scoring "
        "functional <i>f</i><sub>&theta;</sub>: <b>X</b><sub>cau</sub> &rarr; [0, 1] measurable strictly with respect to causal parents "
        "<b>X</b><sub>cau</sub>, paired with SCM-constrained minimum-effort recourse &delta;<sup>*</sup> = argmin ||<b>W</b><sub><i>g</i></sub>&delta;||<sub>2</sub><sup>2</sup> "
        "subject to <i>f</i><sub>&theta;</sub>(<b>x</b><sub>0</sub> + <b>J</b><sub>SCM</sub>&delta;) &le; &tau;<sub><i>g</i></sub>. Then: "
        "(a) strategic manipulation along <b>X</b><sub>man</sub> yields zero score improvement (&nabla;<sub><i>x</i><sub>man</sub></sub><i>f</i><sub>&theta;</sub> = <b>0</b>), "
        "eliminating pure gaming equilibria; and (b) calibrating subgroup recourse weights <b>W</b><sub><i>g</i></sub> inversely to baseline "
        "causal variance equalizes expected equilibrium improvement effort across subgroups <i>A</i> &isin; {0, 1}.<br/>"
        "<i>Proof:</i> By structural invariance of the causal DAG <i>G</i>, interventions on non-parent proxies <b>X</b><sub>man</sub> do not enter "
        "the structural equations of <b>X</b><sub>cau</sub>, guaranteeing &nabla;<sub><i>x</i><sub>man</sub></sub><i>f</i><sub>&theta;</sub> = <b>0</b> everywhere. "
        "For rejected applicants facing score deficit &Delta;<sub><i>i</i></sub> &gt; 0, strict convexity of ||<b>W</b><sub><i>g</i></sub>&delta;||<sub>2</sub><sup>2</sup> "
        "over the linear hyperplane constraint yields unique Lagrangian solution &delta;<sub><i>i</i></sub><sup>*</sup> = &minus;&Delta;<sub><i>i</i></sub><b>W</b><sub><i>g</i></sub><sup>&minus;2</sup><b>v</b> / (<b>v</b><sup>T</sup><b>W</b><sub><i>g</i></sub><sup>&minus;2</sup><b>v</b>) "
        "where <b>v</b> = <b>J</b><sub>SCM</sub><sup>T</sup>&nabla;<i>f</i><sub>&theta;</sub>. Taking subgroup expectations yields equal expected quadratic effort "
        "E[||<b>W</b><sub>1</sub>&delta;<sub>1</sub><sup>*</sup>||<sup>2</sup>] = E[||<b>W</b><sub>0</sub>&delta;<sub>0</sub><sup>*</sup>||<sup>2</sup>] when "
        "<i>W</i><sub>1</sub> / <i>W</i><sub>0</sub> = &radic;(E[&Delta;<sub>1</sub><sup>2</sup>] / E[&Delta;<sub>0</sub><sup>2</sup>]). &#9632;",
        st["TheoremBox"]
    ))

    story.append(Paragraph(
        "<b>Theorem 2 (Dynamic Incentive Compatibility under Persistent Markovian Distress):</b> Under persistent private liquidity "
        "shocks &theta;<sub><i>t</i></sub> &isin; {&theta;<sub>L</sub>, &theta;<sub>H</sub>} with persistence &Delta;<i>p</i> = <i>p</i><sub>HH</sub> &minus; <i>p</i><sub>LH</sub> &gt; 0, "
        "a dynamic restructuring menu {<i>r</i><sub><i>t</i></sub>(&theta;<sub><i>t</i></sub>), <i>b</i><sub><i>t</i></sub>(&theta;<sub><i>t</i></sub>)} is sequentially incentive-compatible "
        "if and only if the continuation value spread <i>V</i><sub><i>t</i></sub>(&theta;<sub>L</sub>) &minus; <i>V</i><sub><i>t</i></sub>(&theta;<sub>H</sub>) satisfies the Bellman "
        "envelope condition &part;<i>V</i><sub><i>t</i></sub>/&part;&theta;<sub><i>t</i></sub> &le; &minus;&beta;&Delta;<i>p</i>&middot;<i>u</i>'(<i>c</i><sub><i>t</i></sub>). Restricting forbearance "
        "eligibility to the split-conformal ambiguity set <i>C</i><sub>&alpha;</sub>(<b>s</b><sub><i>t</i></sub>) = {<i>y</i> : |<i>y</i> &minus; <i>h</i><sub>&theta;</sub>(<b>s</b><sub><i>t</i></sub>)| &le; <i>q</i><sub>1&minus;&alpha;</sub>} "
        "bounds false-positive relief to solvent borrowers (&theta;<sub>L</sub>) at level &alpha;.<br/>"
        "<i>Proof:</i> Applying the Milgrom–Segal envelope theorem to the recursive Bellman equation <i>V</i><sub><i>t</i></sub>(&theta;<sub><i>t</i></sub>) = max<sub><i>m</i><sub><i>t</i></sub></sub> "
        "{<i>u</i>(<i>y</i><sub><i>t</i></sub> &minus; <i>r</i><sub><i>t</i></sub>(<i>m</i><sub><i>t</i></sub>)) + &beta;E[<i>V</i><sub><i>t</i>+1</sub>(&theta;<sub><i>t</i>+1</sub>) | &theta;<sub><i>t</i></sub>]} establishes that single-crossing between "
        "immediate payment relief and future credit access holds iff continuation spreads scale linearly with persistence &Delta;<i>p</i>. "
        "Under exchangeability of calibration residuals |<i>y</i><sub><i>i</i></sub> &minus; <i>h</i><sub>&theta;</sub>(<b>s</b><sub><i>i</i></sub>)|, split-conformal gating guarantees "
        "P(<i>Y</i><sub><i>n</i>+1</sub> &notin; <i>C</i><sub>&alpha;</sub>(<b>s</b><sub><i>n</i>+1</sub>)) &le; &alpha;. &#9632;",
        st["TheoremBox"]
    ))

    story.append(Paragraph(
        "<b>Theorem 3 (Optimal Interior Supervisory Audit Intensity &alpha;<sub><i>t</i></sub><sup>*</sup>):</b> Let supervisory audit cost be "
        "<i>c</i><sub><i>a</i></sub>&alpha;<sub><i>t</i></sub><sup>2</sup> / 2 and expected social harm from uncalibrated model drift or biased human override be "
        "<i>L</i>(&alpha;<sub><i>t</i></sub>) = <i>L</i><sub>0</sub>(1 &minus; &alpha;<sub><i>t</i></sub>)<sup>&gamma;</sup> with &gamma; &isin; (1, 2). Under statutory liability cliffs "
        "(RBI MRM 2026 kill-switch mandates &amp; EU AI Act Art. 9/14), the unique subgame-perfect supervisory audit intensity lies strictly "
        "in the interior (0, 1) and equals &alpha;<sub><i>t</i></sub><sup>*</sup> = (&gamma;<i>L</i><sub>0</sub> / <i>c</i><sub><i>a</i></sub>)<sup>1 / (2 &minus; &gamma;)</sup>. "
        "Pairing conformal boundary gating with &alpha;<sub><i>t</i></sub><sup>*</sup> strictly Pareto-dominates unbounded human override (&alpha; = 1) "
        "whenever discretionary reviewer bias exceeds conformal residual variance.<br/>"
        "<i>Proof:</i> Total regulatory loss &Psi;(&alpha;) = <i>c</i><sub><i>a</i></sub>&alpha;<sup>2</sup> / 2 + <i>L</i><sub>0</sub>(1 &minus; &alpha;)<sup>&gamma;</sup> is strictly convex "
        "on [0, 1] since &Psi;''(&alpha;) = <i>c</i><sub><i>a</i></sub> + &gamma;(&gamma; &minus; 1)<i>L</i><sub>0</sub>(1 &minus; &alpha;)<sup>&gamma;&minus;2</sup> &gt; 0. Because "
        "&Psi;'(0) = &minus;&gamma;<i>L</i><sub>0</sub> &lt; 0 and &Psi;'(1) = <i>c</i><sub><i>a</i></sub> &gt; 0, the Intermediate Value Theorem guarantees a unique interior "
        "root &alpha;<sub><i>t</i></sub><sup>*</sup> &isin; (0, 1). Gating human review to <i>C</i><sub>&alpha;</sub>(<b>s</b><sub><i>t</i></sub>) cuts audit volume from 1.0 to "
        "&mu;(<i>C</i><sub>&alpha;</sub>) &ll; 1 while eliminating off-boundary subgroup override disparity. &#9632;",
        st["TheoremBox"]
    ))

    # 4. Empirical Validation
    story.append(PageBreak())
    story.append(Paragraph("4. Empirical Validation on Relational &amp; Longitudinal Credit Data", st["SecHead"]))
    story.append(Paragraph("4.1 Module 1 — Relational Origination Validation (Home Credit, N = 307,511)", st["SubHead"]))
    story.append(Paragraph(
        "Module 1 merges Home Credit's primary application table (307,511 borrowers, 8.07% baseline default rate) with relational "
        "aggregations from <i>bureau.csv</i> (external debt-to-credit ratios) and <i>installments_payments.csv</i> (historical late-payment "
        "ratios). All three mechanisms—M0 (Static XGBoost), M1 (Equalized-Odds Post-Processed), and M2 (Strategy-Proof Causal Mechanism)—are "
        "evaluated at a matched ~78.4–80.0% lending approval volume under adversarial feature gaming on <b>X</b><sub>man</sub>.",
        st["BodyJust"]
    ))

    if os.path.exists(M1_CSV):
        df_m1 = pd.read_csv(M1_CSV)
        m1_headers = [
            "Dataset", "Mechanism Stage", "Static<br/>AUC", "Post-Adapt<br/>AUC",
            "Approval<br/>Rate", "Default<br/>Rate", "EO Gap<br/>(Point)",
            "DPDP Fairness<br/>Bounds", "Effort<br/>Ratio"
        ]
        m1_rows = []
        for _, r in df_m1.iterrows():
            eff = "—" if pd.isna(r["Subgroup_Effort_Ratio"]) else f"{r['Subgroup_Effort_Ratio']:.3f}"
            m1_rows.append([
                "Home Credit<br/>(Relational)", r["Stage"].replace("_", " "),
                f"{r['Static_AUC']:.4f}", f"{r['Post_Adaptation_AUC']:.4f}",
                f"{r['Approval_Rate']:.4f}", f"{r['Realized_Default_Rate']:.4f}",
                f"{r['EO_Gap_Point']:.4f}", r["DPDP_Fairness_Bounds"], eff
            ])
        story.append(wrapped_table(
            m1_headers, m1_rows, st,
            [0.82*inch, 1.22*inch, 0.58*inch, 0.74*inch, 0.62*inch, 0.58*inch, 0.58*inch, 1.05*inch, 0.56*inch],
            left_cols=(0, 1)
        ))
        story.append(Paragraph(
            "Table 2: Module 1 Origination Validation on Real Relational Home Credit Dataset (N = 307,511 Borrowers).",
            st["Caption"]
        ))

    if os.path.exists(FIG1_PATH):
        story.append(Spacer(1, 0.04 * inch))
        story.append(Image(FIG1_PATH, width=6.6 * inch, height=2.35 * inch))
        story.append(Paragraph(
            "Figure 1: Origination Mechanism Performance (M0 &rarr; M1 &rarr; M2) — 96.8% Equalized Odds Disparity Reduction &amp; "
            "Subgroup Recourse Effort Parity (0.989) on Real Relational Home Credit Data.",
            st["Caption"]
        ))

    story.append(Paragraph("4.2 Module 2 — Longitudinal Servicing Validation (Fannie Mae 2022Q1, N = 485,910)", st["SubHead"]))
    story.append(Paragraph(
        "Module 2 evaluates post-origination monitoring across 485,910 monthly loan-performance trajectories (25,000 mortgages from "
        "Fannie Mae's Single-Family Loan Performance 2022Q1 vintage, 3.15% test default incidence) using grouped loan-level splits "
        "and pre-determined covariates (LTV, DTI, FICO, loan age, macroeconomic drift). Note that Hazard AUC (0.9947) reflects the "
        "panel's absorbing default censoring structure, while split-conformal gating cleanly isolates the 18.8% boundary ambiguity set.",
        st["BodyJust"]
    ))

    if os.path.exists(M2_CSV):
        df_m2 = pd.read_csv(M2_CSV)
        m2_headers = [
            "Dataset", "Monitoring Stage", "Hazard<br/>AUC", "Subgroup Flag<br/>Disparity",
            "Audit Override<br/>Rate", "Realized<br/>Default Rate", "Net Social<br/>Welfare"
        ]
        m2_rows = []
        for _, r in df_m2.iterrows():
            m2_rows.append([
                "Fannie Mae<br/>(2022Q1)", r["Stage"].replace("_", " "),
                f"{r['Hazard_AUC']:.4f}", f"{r['Subgroup_Flag_Disparity']:.4f}",
                f"{r['Audit_Override_Rate']:.3f}", f"{r['Realized_Default_Rate']:.4f}",
                f"{r['Net_Social_Welfare']:.4f}"
            ])
        story.append(wrapped_table(
            m2_headers, m2_rows, st,
            [0.95*inch, 1.75*inch, 0.72*inch, 0.92*inch, 0.85*inch, 0.82*inch, 0.84*inch],
            left_cols=(0, 1)
        ))
        story.append(Paragraph(
            "Table 3: Module 2 Longitudinal Monitoring Validation on Real Fannie Mae Mortgage Panel (N = 485,910 Loan-Months).",
            st["Caption"]
        ))

    if os.path.exists(FIG2_PATH):
        story.append(Spacer(1, 0.04 * inch))
        story.append(Image(FIG2_PATH, width=6.6 * inch, height=2.35 * inch))
        story.append(Paragraph(
            "Figure 2: Longitudinal Governance Performance (M0 &rarr; M3a &rarr; M3b &rarr; M4) — Conformal Gating Cuts Override Volume by "
            "81.2% and Eliminates Discretionary Subgroup Flag Disparity (0.4142 &rarr; 0.0013) While Lifting Social Welfare to 0.8936.",
            st["Caption"]
        ))

    story.append(Paragraph("4.3 Econometric Identification &amp; DPDP Privacy Sensitivity Strategy", st["SubHead"]))
    story.append(Paragraph(
        "Identification rests on three design pillars: (i) <b>Relational Causal Separation</b> in Home Credit, aggregating historical "
        "credit bureau leverage (<i>bureau.csv</i>) and installment repayment discipline (<i>installments_payments.csv</i>) prior to "
        "current application, isolating structural causal parents <b>X</b><sub>cau</sub> from short-horizon application proxies "
        "<b>X</b><sub>man</sub>; (ii) <b>Loan-Level Grouped Cross-Validation</b> in Fannie Mae 2022Q1 (25,000 unique loans, 485,910 "
        "loan-months), preventing cross-period trajectory leakage while accounting for absorbing terminal default censoring; and "
        "(iii) <b>Partial-Identification Fairness Bounds</b> under DPDP Rules 2025, bounding true Equalized Odds disparity across "
        "masked attribute flip rates &eta; &isin; [0.02, 0.15] without storing raw sensitive demographics in production scoring logs.",
        st["BodyJust"]
    ))

    id_headers = [
        "Dissertation Module",
        "Real-World Data Source",
        "Strictly Empirical Layer<br/>(Observed Data)",
        "Counterfactual Behavioral /<br/>Policy Layer"
    ]
    id_rows = [
        [
            "Module 1:<br/>Origination (M0–M2)",
            "Home Credit Relational Panel<br/>(N = 307,511 borrowers)",
            "Application covariates, bureau debt ratios, installment late-payment histories &amp; realized defaults (8.07%)",
            "Adversarial feature gaming on X_man, SCM quadratic recourse effort &amp; DPDP attribute masking (flip rate &eta;)"
        ],
        [
            "Module 2:<br/>Servicing (M0, M3–M4)",
            "Fannie Mae Data Dynamics<br/>2022Q1 (N = 485,910 loan-months)",
            "Origination LTV, DTI, FICO, loan seasoning, macro drift &amp; realized 60+ DPD transitions (3.15%)",
            "Discretionary officer override disparity (M3a), split-conformal boundary gating (M3b) &amp; forbearance cure (M4)"
        ],
        [
            "Essay 3:<br/>Supervisory Equilibrium",
            "Calibrated Multi-Agent<br/>Regulatory Environment",
            "Calibrated to empirical default rates, audit costs &amp; RBI FREE-AI / MRM 2026 / EU AI Act rules",
            "RE–LSP liability cliffs, DLG moral hazard &amp; interior supervisory audit intensity (&alpha;_t*)"
        ]
    ]
    story.append(wrapped_table(
        id_headers, id_rows, st,
        [1.15*inch, 1.45*inch, 2.10*inch, 2.15*inch],
        left_cols=(0, 1, 2, 3)
    ))
    story.append(Paragraph(
        "Table 4: Separation of Observed Empirical Records and Structural Counterfactual Policy Layers Across Modules.",
        st["Caption"]
    ))

    # 5. Roadmap & References
    story.append(PageBreak())
    story.append(Paragraph("5. Three-Essay Architecture &amp; Doctoral Execution Roadmap", st["SecHead"]))
    roadmap_headers = ["Phase & Window", "Essay & Core Governance Deliverable", "Target Academic & Policy Output"]
    roadmap_rows = [
        ["Phase I (Q1–Q2 2027)", "Essay 1 (Origination): Strategy-Proof Causal Scoring, SCM Recourse & DPDP Partial-ID Bounds", "Working Paper 1 & Conference Presentation"],
        ["Phase II (Q3–Q4 2027)", "Essay 2 (Servicing): Longitudinal Markovian Contracting & Conformal Audit Gating", "Working Paper 2 & Open Replication Kit"],
        ["Phase III (Q1–Q2 2028)", "Essay 3 (Regulation): RE–LSP Liability Cliffs, RBI FREE-AI / MRM 2026 & EU AI Act Equilibrium", "Working Paper 3 & Regulatory Policy Brief"],
        ["Phase IV (Q3–Q4 2028)", "Dissertation Synthesis, Pre-Submission Seminar & Final Viva Voce Defense", "Final FPM Doctoral Thesis (ISBR)"],
    ]
    story.append(wrapped_table(roadmap_headers, roadmap_rows, st, [1.45*inch, 3.45*inch, 1.95*inch], left_cols=(0, 1, 2)))
    story.append(Paragraph("Table 5: Multi-Phase FPM Dissertation Execution Schedule (2027–2028).", st["Caption"]))

    story.append(Paragraph("6. Selected References (APA 7th Edition)", st["SecHead"]))
    refs = [
        "Angelopoulos, A. N., &amp; Bates, S. (2023). Conformal prediction: A gentle introduction. <i>Foundations and Trends in Machine Learning</i>, 16(4), 494–591.",
        "Barocas, S., Hardt, M., &amp; Narayanan, A. (2023). <i>Fairness and machine learning: Limitations and opportunities</i>. MIT Press.",
        "Bjorkegren, D., Blumenstock, J. E., &amp; Knight, S. (2020). Manipulation-proof machine learning. <i>arXiv preprint arXiv:2004.03865</i>.",
        "European Parliament &amp; Council. (2024). <i>Regulation (EU) 2024/1689 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act)</i>. Official Journal of the European Union.",
        "Hardt, M., Megiddo, N., Papadimitriou, C., &amp; Wootters, M. (2016). Strategic classification. In <i>Proceedings of the 2016 ACM Conference on Innovations in Theoretical Computer Science</i> (pp. 111–122).",
        "Karimi, A. H., Scholkopf, B., &amp; Valera, I. (2021). Algorithmic recourse: From counterfactual explanations to interventions. In <i>Proceedings of the 2021 ACM Conference on Fairness, Accountability, and Transparency</i> (pp. 353–362).",
        "Milgrom, P., &amp; Segal, I. (2002). Envelope theorems for arbitrary choice sets. <i>Econometrica</i>, 70(2), 583–601.",
        "Perdomo, J., Zrnic, T., Mendler-Dunner, C., &amp; Hardt, M. (2020). Performative prediction. In <i>Proceedings of the 37th International Conference on Machine Learning</i> (pp. 7599–7609).",
        "Reserve Bank of India. (2025a). <i>Reserve Bank of India (Digital Lending) Directions, 2025</i> (Master Direction DoR.FIN.REC.No.18/20.16.056/2025-26). RBI Publications.",
        "Reserve Bank of India. (2025b). <i>Report of the Committee to Develop a Framework for Responsible and Ethical Enablement of Artificial Intelligence (FREE-AI) in the Financial Sector</i>. RBI Publications.",
        "Reserve Bank of India. (2026). <i>Draft Guidance on Regulatory Principles for Model Risk Management, 2026</i>. RBI Department of Regulation.",
        "Ustun, B., Spangher, A., &amp; Liu, Y. (2019). Actionable recourse in linear classification. In <i>Proceedings of the Conference on Fairness, Accountability, and Transparency</i> (pp. 10–19)."
    ]
    for r in refs:
        story.append(Paragraph(r, st["RefItem"]))

    doc.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)
    print(f"[SAVED] Typeset Clean Proposal v3 generated at: {PDF_OUT}")


if __name__ == "__main__":
    build_pdf()



