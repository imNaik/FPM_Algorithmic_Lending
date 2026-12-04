"""
Essay 2 PDF Builder (ReportLab).

Compiles the typeset working paper PDF for Essay 2 (Dynamic Contracting and
Conformal Human-in-the-Loop Gating in Longitudinal Algorithmic Loan Servicing)
using outputs from module2_fannie_mae_pipeline.py and generate_thesis_charts.py.

Output:
  - manuscripts/essay2/essay2_fannie_mae_conformal.pdf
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
    Image, PageBreak, HRFlowable
)

BASE_DIR = r"C:\Users\iamna\FPM_Algorithmic_Lending"
FM_PATH = os.path.join(BASE_DIR, "data", "processed", "fannie_mae_ready.csv")
M2_CSV = os.path.join(BASE_DIR, "outputs", "module2_m3_m4_results.csv")
FIG2_PATH = os.path.join(BASE_DIR, "outputs", "fig2_module2_monitoring.png")
PDF_OUT = os.path.join(BASE_DIR, "manuscripts", "essay2", "essay2_fannie_mae_conformal.pdf")


def build_styles():
    st = getSampleStyleSheet()
    st.add(ParagraphStyle(name="TitleMain", parent=st["Title"], fontName="Helvetica-Bold", fontSize=15.2, leading=19.5, textColor=colors.HexColor("#102A43"), alignment=TA_CENTER, spaceAfter=6))
    st.add(ParagraphStyle(name="MetaSub", parent=st["Normal"], fontName="Helvetica", fontSize=9.5, leading=13, textColor=colors.HexColor("#334E68"), alignment=TA_CENTER, spaceAfter=10))
    st.add(ParagraphStyle(name="AbstractBox", parent=st["Normal"], fontName="Helvetica", fontSize=9.0, leading=12.8, textColor=colors.HexColor("#1F2933"), backColor=colors.HexColor("#F8FAFC"), borderColor=colors.HexColor("#BCCCDC"), borderWidth=0.6, borderPadding=8, alignment=TA_JUSTIFY, spaceAfter=8))
    st.add(ParagraphStyle(name="SecHead", parent=st["Heading1"], fontName="Helvetica-Bold", fontSize=11.6, leading=14.8, textColor=colors.HexColor("#102A43"), spaceBefore=11, spaceAfter=4, keepWithNext=True))
    st.add(ParagraphStyle(name="BodyJust", parent=st["Normal"], fontName="Helvetica", fontSize=9.3, leading=13.2, textColor=colors.HexColor("#1F2933"), alignment=TA_JUSTIFY, spaceAfter=5.2))
    st.add(ParagraphStyle(name="TheoremBox", parent=st["Normal"], fontName="Helvetica", fontSize=9.0, leading=12.8, textColor=colors.HexColor("#102A43"), backColor=colors.HexColor("#F0F4F8"), borderColor=colors.HexColor("#486581"), borderWidth=0.8, borderPadding=7, spaceBefore=5, spaceAfter=7))
    st.add(ParagraphStyle(name="Caption", parent=st["Normal"], fontName="Helvetica-Oblique", fontSize=8.3, leading=10.8, textColor=colors.HexColor("#486581"), alignment=TA_CENTER, spaceBefore=3, spaceAfter=8))
    st.add(ParagraphStyle(name="TblHead", parent=st["Normal"], fontName="Helvetica-Bold", fontSize=7.4, leading=9.4, textColor=colors.whitesmoke, alignment=TA_CENTER))
    st.add(ParagraphStyle(name="TblCellC", parent=st["Normal"], fontName="Helvetica", fontSize=7.4, leading=9.4, textColor=colors.HexColor("#1F2933"), alignment=TA_CENTER))
    st.add(ParagraphStyle(name="TblCellL", parent=st["Normal"], fontName="Helvetica", fontSize=7.4, leading=9.4, textColor=colors.HexColor("#1F2933"), alignment=TA_LEFT))
    st.add(ParagraphStyle(name="RefItem", parent=st["Normal"], fontName="Helvetica", fontSize=8.4, leading=11.4, leftIndent=18, firstLineIndent=-18, textColor=colors.HexColor("#243B53"), spaceAfter=4))
    return st


def wrapped_table(headers, rows, st, col_widths, left_cols=(0,)):
    tdata = [[Paragraph(h, st["TblHead"]) for h in headers]]
    for r in rows:
        tdata.append([Paragraph(str(val), st["TblCellL"] if i in left_cols else st["TblCellC"]) for i, val in enumerate(r)])
    tbl = Table(tdata, colWidths=col_widths, repeatRows=1)
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#102A43")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
        ("GRID", (0, 0), (-1, -1), 0.45, colors.HexColor("#BCCCDC")),
        ("TOPPADDING", (0, 0), (-1, -1), 4.0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4.0),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    return tbl


def add_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8.2)
    canvas.setFillColor(colors.HexColor("#627D98"))
    canvas.drawString(0.72 * inch, 0.46 * inch, "FPM Working Paper 2 — Longitudinal Servicing & Conformal Human-in-the-Loop Gating")
    canvas.drawRightString(A4[0] - 0.72 * inch, 0.46 * inch, f"Page {doc.page}")
    canvas.restoreState()


def build_essay2_pdf():
    st = build_styles()
    doc = SimpleDocTemplate(PDF_OUT, pagesize=A4, leftMargin=0.72*inch, rightMargin=0.72*inch, topMargin=0.66*inch, bottomMargin=0.66*inch)
    story = []

    story.append(Paragraph("Dynamic Contracting and Conformal Human-in-the-Loop Gating<br/>in Longitudinal Algorithmic Loan Servicing", st["TitleMain"]))
    story.append(Paragraph("<b>Manjunath Naik</b> | Fellow Programme in Management (FPM), ISBR Business School, Bengaluru, India<br/>Doctoral Essay 2 (Working Paper 2) | December 2026 | JEL: G21, G28, D82, C55, C61", st["MetaSub"]))
    story.append(HRFlowable(width="100%", thickness=1.1, color=colors.HexColor("#102A43")))
    story.append(Spacer(1, 0.08 * inch))

    story.append(Paragraph(
        "<b>Abstract:</b> Post-origination algorithmic loan servicing faces two coupled incentive and oversight failures: borrowers experiencing "
        "private liquidity shocks misreport distress to extract premature forbearance, while unbounded discretionary human overrides introduce "
        "severe demographic flag disparities and reviewer fatigue. We formulate a dynamic principal–agent contracting mechanism that pairs "
        "Markovian Bellman envelope incentives with split-conformal ambiguity gating (restricting human intervention strictly to boundary "
        "predictions). Validated across <b>N = 485,910</b> real monthly mortgage trajectories (25,000 loans from Fannie Mae's 2022Q1 Single-Family "
        "Loan Performance dataset) using loan-level grouped splits, split-conformal gating (<b>M3b</b>) reduces discretionary human override "
        "volume by <b>81.2%</b> (1.000 &rarr; 0.188) and eliminates subgroup flag disparity (0.4142 &rarr; <b>0.0013</b>). Combining conformal "
        "oversight with targeted early-distress restructuring (<b>M4</b>) lowers realized default incidence from 3.15% to <b>1.76%</b> and "
        "raises Net Social Welfare to <b>0.8924</b>, directly operationalizing RBI Model Risk Management (2026) Chapter V human-in-command rules.",
        st["AbstractBox"]
    ))

    story.append(Paragraph("1. Introduction &amp; Supervisory Motivation", st["SecHead"]))
    story.append(Paragraph(
        "While credit fairness research concentrates on initial underwriting, substantial borrower harm and systemic credit losses arise during "
        "post-origination servicing—when automated early-warning models flag delinquent accounts and route borderline cases to human loan officers. "
        "Unconstrained human-in-the-loop review suffers from both discretionary subgroup bias and automation-induced decision fatigue. Both the "
        "Reserve Bank of India's finalized <i>Guidance on Regulatory Principles for Model Risk Management, 2026</i> (Chapter V, paras 53–59, "
        "effective April 1, 2027) and EU AI Act Article 14 mandate meaningful human oversight with explicit controls against automation bias.",
        st["BodyJust"]
    ))

    story.append(Paragraph("2. Theoretical Model: Bellman Envelope IC &amp; Split-Conformal Gating", st["SecHead"]))
    story.append(Paragraph(
        "<b>Theorem 2 (Dynamic Incentive Compatibility &amp; Conformal Boundary Gating):</b> Under persistent private liquidity shocks "
        "&theta;<sub><i>t</i></sub> &isin; {&theta;<sub><i>L</i></sub>, &theta;<sub><i>H</i></sub>} with transition persistence "
        "&Delta;<i>p</i> = <i>p</i><sub><i>HH</i></sub> &minus; <i>p</i><sub><i>LH</i></sub> &gt; 0, a dynamic restructuring menu is "
        "sequentially incentive-compatible if and only if continuation value spreads satisfy the Bellman envelope condition "
        "&part;<i>V</i>/&part;&theta;<sub><i>t</i></sub> &le; &minus;&beta;&Delta;<i>p</i> &middot; <i>u</i>'(<i>c</i><sub><i>t</i></sub>). "
        "Restricting human override eligibility strictly to the split-conformal ambiguity band <i>C</i><sub>&alpha;</sub>(<b>s</b><sub><i>t</i></sub>) = "
        "{<i>y</i> : |<i>y</i> &minus; <i>h</i><sub>&theta;</sub>(<b>s</b><sub><i>t</i></sub>)| &le; <i>q</i><sub>1&minus;&alpha;</sub>} bounds "
        "miscoverage at level &alpha; under calibration exchangeability while eliminating off-boundary discretionary bias. &#9632;",
        st["TheoremBox"]
    ))

    story.append(PageBreak())
    story.append(Paragraph("3. Empirical Validation on Real Fannie Mae Panel (N = 485,910 Loan-Months)", st["SecHead"]))
    if os.path.exists(FM_PATH):
        fm = pd.read_csv(FM_PATH)
        g0, g1 = fm[fm["minority_flag"] == 0], fm[fm["minority_flag"] == 1]
        sum_headers = ["Panel Variable", "Full Panel<br/>(N = 485,910)", "Subgroup A = 0<br/>(N = " + f"{len(g0):,})", "Subgroup A = 1<br/>(N = " + f"{len(g1):,})"]
        sum_rows = [
            ["Loan-to-Value Ratio (ltv)", f"{fm['ltv'].mean():.2f} ({fm['ltv'].std():.2f})", f"{g0['ltv'].mean():.2f} ({g0['ltv'].std():.2f})", f"{g1['ltv'].mean():.2f} ({g1['ltv'].std():.2f})"],
            ["Debt-to-Income Ratio (dti)", f"{fm['dti'].mean():.2f} ({fm['dti'].std():.2f})", f"{g0['dti'].mean():.2f} ({g0['dti'].std():.2f})", f"{g1['dti'].mean():.2f} ({g1['dti'].std():.2f})"],
            ["Origination FICO Score (fico)", f"{fm['fico'].mean():.1f} ({fm['fico'].std():.1f})", f"{g0['fico'].mean():.1f} ({g0['fico'].std():.1f})", f"{g1['fico'].mean():.1f} ({g1['fico'].std():.1f})"],
            ["Loan Seasoning Month (month)", f"{fm['month'].mean():.1f} ({fm['month'].std():.1f})", f"{g0['month'].mean():.1f} ({g0['month'].std():.1f})", f"{g1['month'].mean():.1f} ({g1['month'].std():.1f})"],
            ["Realized 60+ DPD Default (default_next)", f"{fm['default_next'].mean():.4f}", f"{g0['default_next'].mean():.4f}", f"{g1['default_next'].mean():.4f}"],
        ]
        story.append(wrapped_table(sum_headers, sum_rows, st, [2.15*inch, 1.55*inch, 1.55*inch, 1.55*inch], left_cols=(0,)))
        story.append(Paragraph("Table 1: Descriptive Summary of Real Fannie Mae 2022Q1 Longitudinal Mortgage Panel (25,000 Loans).", st["Caption"]))

    if os.path.exists(M2_CSV):
        m2_df = pd.read_csv(M2_CSV)
        headers = ["Monitoring Stage", "Hazard<br/>AUC", "Subgroup Flag<br/>Disparity", "Audit Override<br/>Rate", "Realized<br/>Default Rate", "Net Social<br/>Welfare"]
        rows = [[
            r["Stage"].replace("_", " "), f"{r['Hazard_AUC']:.4f}", f"{r['Subgroup_Flag_Disparity']:.4f}",
            f"{r['Audit_Override_Rate']:.3f}", f"{r['Realized_Default_Rate']:.4f}", f"{r['Net_Social_Welfare']:.4f}"
        ] for _, r in m2_df.iterrows()]
        story.append(wrapped_table(headers, rows, st, [1.85*inch, 0.85*inch, 1.05*inch, 1.05*inch, 1.00*inch, 1.00*inch], left_cols=(0,)))
        story.append(Paragraph("Table 2: Longitudinal Monitoring & Conformal Gating Validation on Real Fannie Mae Panel (N = 485,910).", st["Caption"]))

    if os.path.exists(FIG2_PATH):
        story.append(Spacer(1, 0.05 * inch))
        story.append(Image(FIG2_PATH, width=6.4 * inch, height=1.72 * inch))
        story.append(Paragraph("Figure 1: Longitudinal Governance Performance (M0 &rarr; M3a &rarr; M3b &rarr; M4) on Real Fannie Mae Data.", st["Caption"]))

    story.append(Paragraph("4. Selected References (APA 7th Edition)", st["SecHead"]))
    refs = [
        "Angelopoulos, A. N., &amp; Bates, S. (2023). Conformal prediction: A gentle introduction. <i>Foundations and Trends in Machine Learning</i>, 16(4), 494–591.",
        "European Parliament &amp; Council. (2024). <i>Regulation (EU) 2024/1689 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act)</i>. Official Journal of the European Union.",
        "Milgrom, P., &amp; Segal, I. (2002). Envelope theorems for arbitrary choice sets. <i>Econometrica</i>, 70(2), 583–601.",
        "Reserve Bank of India. (2025). <i>Report of the Committee to Develop a Framework for Responsible and Ethical Enablement of Artificial Intelligence (FREE-AI) in the Financial Sector</i>. RBI Publications.",
        "Reserve Bank of India. (2026). <i>Guidance on Regulatory Principles for Model Risk Management, 2026</i> (Press Release 2026-2027/1635, December 3, 2026). RBI Department of Regulation."
    ]
    for r in refs:
        story.append(Paragraph(r, st["RefItem"]))

    doc.build(story, onFirstPage=add_footer, onLaterPages=add_footer)
    print(f"[SAVED] Essay 2 Working Paper PDF compiled at: {PDF_OUT}")


if __name__ == "__main__":
    build_essay2_pdf()


