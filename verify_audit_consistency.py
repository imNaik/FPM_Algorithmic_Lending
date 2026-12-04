import csv
import pathlib
import re

CSV_PATH = pathlib.Path("broker_audit_coding_log.csv")
TEX_PATH = pathlib.Path("broker_audit_table.tex")

BROKER_KEY_MAP = {
    "Zerodha Broking Ltd.": "Zerodha",
    "RKSV Securities India Pvt. Ltd. (Upstox)": "Upstox",
    "Angel One Ltd.": "Angel One",
    "Geojit Financial Services Ltd.": "Geojit",
}


def parse_tex_scores(tex_text: str) -> dict[str, dict[str, int]]:
    # Split table body on \midrule blocks
    chunks = tex_text.split(r"\midrule")
    tex_scores: dict[str, dict[str, int]] = {}

    for chunk in chunks:
        short_key = None
        for _, label in BROKER_KEY_MAP.items():
            if re.search(rf"\b{re.escape(label)}\b", chunk):
                short_key = label
                break
        if not short_key:
            continue

        pairs = dict(
            re.findall(r"\b(N1|N2|W|E|T|S1)\s*:\s*([01])\b", chunk)
        )
        r_match = re.search(r"\\textbf\{([0-3])\}(?:\\tnote\{[a-z]\})?", chunk)
        if len(pairs) == 6 and r_match:
            tex_scores[short_key] = {
                "N1": int(pairs["N1"]),
                "N2": int(pairs["N2"]),
                "W": int(pairs["W"]),
                "E": int(pairs["E"]),
                "T": int(pairs["T"]),
                "S1": int(pairs["S1"]),
                "R_Score": int(r_match.group(1)),
            }

    return tex_scores


def main() -> None:
    if not CSV_PATH.exists():
        raise FileNotFoundError(f"Missing {CSV_PATH}")
    if not TEX_PATH.exists():
        raise FileNotFoundError(f"Missing {TEX_PATH}")

    tex_scores = parse_tex_scores(TEX_PATH.read_text(encoding="utf-8"))
    rows = list(csv.DictReader(CSV_PATH.open(encoding="utf-8")))

    mismatches = 0
    for row in rows:
        broker = row["broker"].strip()
        short_key = BROKER_KEY_MAP.get(broker)
        if not short_key or short_key not in tex_scores:
            print(f"[WARN] Unmapped or missing in .tex: {row['snapshot_file']} ({broker})")
            mismatches += 1
            continue

        t_vals = tex_scores[short_key]
        diffs = []
        for col in ["N1", "N2", "W", "E", "T", "S1", "R_Score"]:
            c_val = int(row[col])
            if c_val != t_vals[col]:
                diffs.append(f"{col}: CSV={c_val} vs TEX={t_vals[col]}")

        if diffs:
            print(f"[MISMATCH] {row['snapshot_file']} ({short_key}) -> " + ", ".join(diffs))
            mismatches += 1
        else:
            print(f"[OK] {row['snapshot_file']} ({short_key}) matches broker_audit_table.tex")

    print(f"\nChecked {len(rows)} CSV rows against {TEX_PATH.name}. Mismatches: {mismatches}")


if __name__ == "__main__":
    main()
