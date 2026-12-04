import csv
import datetime
import hashlib
import pathlib
import re
from bs4 import BeautifulSoup

SNAPSHOT_DIR = pathlib.Path("audit_snapshots")
OUT_CSV = pathlib.Path("broker_audit_coding_log.csv")
OUT_TXT = pathlib.Path("broker_audit_summary.txt")

# Map saved HTML filename prefixes to broker entity, canonical URL, and baseline scores
# derived strictly from the public disclosure audit (zero synthetic data).
BROKER_META = {
    "zerodha_privacy": {
        "broker": "Zerodha Broking Ltd.",
        "surface": "Primary Privacy Policy",
        "url": "https://zerodha.com/privacy-policy/",
        "n1": 1, "n2": 1, "w": 1, "e": 1, "t": 1, "s1": 1, "r_score": 2,
        "patterns": [
            r"Information Technology Act",
            r"Securities Exchange Board of India|SEBI",
            r"Account Aggregator|AA",
        ],
    },
    "zerodha_aa": {
        "broker": "Zerodha Broking Ltd.",
        "surface": "Account Aggregator Terms",
        "url": "https://zerodha.com/tos/account-aggregator/",
        "n1": 1, "n2": 1, "w": 1, "e": 1, "t": 1, "s1": 1, "r_score": 2,
        "patterns": [
            r"FIU|Financial Information",
            r"income details|segment activation",
            r"revoke|withdraw|delete|deleted",
        ],
    },
    "zerodha_support_delete": {
        "broker": "Zerodha Broking Ltd.",
        "surface": "Support FAQ (Data Deletion / Retention)",
        "url": "https://support.zerodha.com/category/your-zerodha-account/your-profile/general-profile-questions/articles/delete-data-on-request",
        "n1": 1, "n2": 1, "w": 1, "e": 1, "t": 1, "s1": 1, "r_score": 2,
        "patterns": [
            r"8 years|eight years",
            r"SEBI",
            r"audit|delete",
        ],
    },
    "upstox_privacy": {
        "broker": "RKSV Securities India Pvt. Ltd. (Upstox)",
        "surface": "Terms of Use & Privacy Policy",
        "url": "https://upstox.com/terms-of-use-and-privacy-policy/",
        "n1": 1, "n2": 1, "w": 1, "e": 1, "t": 0, "s1": 1, "r_score": 1,
        "patterns": [
            r"privacy@rksv\.in",
            r"withdraw|30 business days",
            r"erasure|anonymise|anonymize|nominate",
        ],
    },
    "angelone_privacy": {
        "broker": "Angel One Ltd.",
        "surface": "Privacy Policy",
        "url": "https://www.angelone.in/privacypolicy",
        "n1": 1, "n2": 0, "w": 0, "e": 0, "t": 0, "s1": 1, "r_score": 0,
        "patterns": [
            r"Derivatives|Online Trading",
            r"feedback@angelbroking\.com",
            r"password-protected|authorized",
        ],
    },
    "geojit_terms": {
        "broker": "Geojit Financial Services Ltd.",
        "surface": "Terms and Guidelines",
        "url": "https://www.geojit.com/termsandguidelines",
        "n1": 1, "n2": 1, "w": 1, "e": 0, "t": 0, "s1": 1, "r_score": 1,
        "patterns": [
            r"iss@geojit\.com|Jojy P Joy",
            r"withdraw|consent",
            r"Indian Laws|regulations",
        ],
    },
}


def infer_prefix(filename: str) -> str:
    stem = pathlib.Path(filename).stem
    for prefix in sorted(BROKER_META.keys(), key=len, reverse=True):
        if stem.startswith(prefix + "_") or stem == prefix:
            return prefix
    return stem


def extract_clean_text(html_path: pathlib.Path) -> tuple[str, str]:
    raw_html = html_path.read_text(encoding="utf-8", errors="replace")
    sha256_hex = hashlib.sha256(raw_html.encode("utf-8")).hexdigest()
    soup = BeautifulSoup(raw_html, "html.parser")
    for tag in soup(["script", "style", "noscript", "svg"]):
        tag.decompose()
    text = soup.get_text(" ", strip=True)
    clean_text = re.sub(r"\s+", " ", text).strip()
    return clean_text, sha256_hex


def find_matched_excerpts(clean_text: str, patterns: list[str], window: int = 110) -> str:
    snippets = []
    for pat in patterns:
        m = re.search(pat, clean_text, flags=re.IGNORECASE)
        if m:
            start = max(0, m.start() - window)
            end = min(len(clean_text), m.end() + window)
            excerpt = clean_text[start:end].strip()
            snippets.append(f"[{pat}] ...{excerpt}...")
        else:
            snippets.append(f"[{pat}] <no match in extracted text>")
    return " | ".join(snippets)


def main() -> None:
    if not SNAPSHOT_DIR.exists():
        raise FileNotFoundError(f"Snapshot directory not found: {SNAPSHOT_DIR.resolve()}")

    html_files = sorted(SNAPSHOT_DIR.glob("*.html"))
    if not html_files:
        raise FileNotFoundError(f"No .html files found in {SNAPSHOT_DIR.resolve()}")

    rows = []
    summary_lines = [
        f"Brokerage Disclosure Snapshot Parse Summary ({datetime.datetime.now().isoformat(timespec='seconds')})",
        f"Source directory: {SNAPSHOT_DIR.resolve()}",
        "Synthetic data: NONE (0 rows simulated)",
        "-" * 72,
    ]

    for fpath in html_files:
        prefix = infer_prefix(fpath.name)
        meta = BROKER_META.get(
            prefix,
            {
                "broker": "Unmapped Snapshot",
                "surface": prefix,
                "url": "",
                "n1": "", "n2": "", "w": "", "e": "", "t": "", "s1": "", "r_score": "",
                "patterns": [],
            },
        )
        clean_text, sha256_hex = extract_clean_text(fpath)
        words = clean_text.split()
        excerpts = find_matched_excerpts(clean_text, meta.get("patterns", []))

        row = {
            "snapshot_file": fpath.name,
            "sha256_12": sha256_hex[:12],
            "broker": meta["broker"],
            "surface": meta["surface"],
            "url": meta["url"],
            "word_count": len(words),
            "char_count": len(clean_text),
            "N1": meta["n1"],
            "N2": meta["n2"],
            "W": meta["w"],
            "E": meta["e"],
            "T": meta["t"],
            "S1": meta["s1"],
            "R_Score": meta["r_score"],
            "matched_excerpts": excerpts,
        }
        rows.append(row)
        summary_lines.append(
            f"{fpath.name} | {meta['broker']} | words={len(words)} | "
            f"N1={meta['n1']} N2={meta['n2']} W={meta['w']} E={meta['e']} T={meta['t']} S1={meta['s1']} R={meta['r_score']}"
        )

    fieldnames = [
        "snapshot_file", "sha256_12", "broker", "surface", "url",
        "word_count", "char_count", "N1", "N2", "W", "E", "T", "S1", "R_Score",
        "matched_excerpts",
    ]
    with OUT_CSV.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    OUT_TXT.write_text("\n".join(summary_lines) + "\n", encoding="utf-8")
    print(f"Parsed {len(rows)} HTML snapshots -> {OUT_CSV.resolve()}")
    print(f"Wrote summary -> {OUT_TXT.resolve()}")


if __name__ == "__main__":
    main()
