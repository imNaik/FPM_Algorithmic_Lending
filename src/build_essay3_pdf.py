"""
Essay 3 LaTeX & PDF Builder.

Synchronizes the 27-row table from outputs/option4_killswitch_grid.csv into
manuscripts/essay3/essay3_dlg_killswitch_governance.tex and compiles
manuscripts/essay3/essay3_dlg_killswitch_governance.pdf via pdflatex.
"""

import os
import subprocess
import pandas as pd

BASE_DIR = r"C:\Users\iamna\FPM_Algorithmic_Lending"
GRID_CSV = os.path.join(BASE_DIR, "outputs", "option4_killswitch_grid.csv")
TEX_PATH = os.path.join(BASE_DIR, "manuscripts", "essay3", "essay3_dlg_killswitch_governance.tex")
OUT_DIR = os.path.join(BASE_DIR, "manuscripts", "essay3")


def _tex_escape(val: str) -> str:
    return str(val).replace("_", "\\_")


def sync_grid_into_tex(csv_path: str, tex_path: str) -> None:
    """Replace table rows between ESSAY3_GRID_ROWS_START and ESSAY3_GRID_ROWS_END."""
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Missing grid CSV: {csv_path}")
    if not os.path.exists(tex_path):
        raise FileNotFoundError(f"Missing LaTeX source: {tex_path}")

    df = pd.read_csv(csv_path)
    formatted_lines = []
    for _, r in df.iterrows():
        line = (
            f"{_tex_escape(r['Regime'])} & "
            f"{float(r['DLG_Cap']):.2f} & "
            f"{float(r['KillSwitch_Threshold_kappa']):.3f} & "
            f"{float(r['Gov_Risk_Score']):.4f} & "
            f"{int(r['KillSwitch_Triggered'])} & "
            f"{float(r['Optimal_Effort_e_star']):.2f} & "
            f"{float(r['LSP_Effort_Cost']):.5f} & "
            f"{float(r['Effective_Loss_Rate']):.4f} & "
            f"{float(r['LSP_Absorbed_Loss']):.4f} & "
            f"{float(r['RE_Cliff_Exposure']):.4f} & "
            f"{float(r['LSP_Net_Payoff']):.6f} & "
            f"{float(r['RE_Net_Payoff']):.6f} \\\\"
        )
        formatted_lines.append(line)

    start_marker = "% ESSAY3_GRID_ROWS_START"
    end_marker = "% ESSAY3_GRID_ROWS_END"

    with open(tex_path, "r", encoding="utf-8") as f:
        content = f.read()

    if start_marker not in content or end_marker not in content:
        raise ValueError("Grid markers missing in LaTeX source.")

    prefix, rest = content.split(start_marker, 1)
    _, suffix = rest.split(end_marker, 1)
    new_content = (
        f"{prefix}{start_marker}\n"
        + "\n".join(formatted_lines)
        + f"\n{end_marker}{suffix}"
    )

    with open(tex_path, "w", encoding="utf-8") as f:
        f.write(new_content)
    print(f"[SYNCED] {len(formatted_lines)} rows into {tex_path}")


def compile_pdf(tex_path: str, out_dir: str) -> None:
    """Compile LaTeX source to PDF using two pdflatex passes."""
    cmd = [
        "pdflatex",
        "-interaction=nonstopmode",
        f"-output-directory={out_dir}",
        tex_path,
    ]
    for pass_num in (1, 2):
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0:
            print(res.stdout[-2000:])
            print(res.stderr[-2000:])
            raise RuntimeError(f"pdflatex failed on pass {pass_num} (exit code {res.returncode}).")
    pdf_path = os.path.splitext(tex_path)[0] + ".pdf"
    print(f"[COMPILED] {pdf_path}")


def main() -> None:
    sync_grid_into_tex(GRID_CSV, TEX_PATH)
    compile_pdf(TEX_PATH, OUT_DIR)


if __name__ == "__main__":
    main()
