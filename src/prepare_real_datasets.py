"""
Dataset Preparation Script for Real Credit Panels.

Processes raw relational Home Credit files and Fannie Mae longitudinal mortgage
records into analysis-ready CSVs under data/processed/ (no synthetic fallback).
"""
import os
import glob
import warnings
import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")

RAW_DIR = r"C:\Users\iamna\FPM_Algorithmic_Lending\data\raw"
PROC_DIR = r"C:\Users\iamna\FPM_Algorithmic_Lending\data\processed"
os.makedirs(PROC_DIR, exist_ok=True)


def prepare_home_credit():
    """
    Aggregates Kaggle Home Credit relational tables (application_train.csv, bureau.csv,
    installments_payments.csv) into the exact schema required by module1_pipeline.py:
      - Target: TARGET
      - X_IMM: CODE_GENDER, DAYS_BIRTH, NAME_EDUCATION_TYPE, REGION_RATING_CLIENT
      - X_MAN: AMT_REQ_CREDIT_BUREAU_QRT, DAYS_LAST_PHONE_CHANGE, UNVERIFIED_INCOME_RATIO
      - X_CAU: EXT_SOURCE_1, EXT_SOURCE_2, EXT_SOURCE_3, ANNUITY_CREDIT_RATIO,
               BUREAU_DEBT_CREDIT_RATIO, INST_LATE_PAY_RATIO
    """
    app_path = os.path.join(RAW_DIR, "application_train.csv")
    if not os.path.exists(app_path):
        print(f"[SKIP] Home Credit raw file not found at: {app_path}")
        print("       Download 'application_train.csv' (and optionally 'bureau.csv', 'installments_payments.csv') into data\\raw\\")
        return False

    print("[HOME CREDIT] Reading application_train.csv...")
    use_cols = [
        "SK_ID_CURR", "TARGET", "CODE_GENDER", "DAYS_BIRTH",
        "NAME_EDUCATION_TYPE", "REGION_RATING_CLIENT",
        "AMT_REQ_CREDIT_BUREAU_QRT", "DAYS_LAST_PHONE_CHANGE",
        "AMT_INCOME_TOTAL", "AMT_CREDIT", "AMT_ANNUITY",
        "EXT_SOURCE_1", "EXT_SOURCE_2", "EXT_SOURCE_3"
    ]
    df = pd.read_csv(app_path, usecols=use_cols)

    # Core engineered ratios
    df["ANNUITY_CREDIT_RATIO"] = df["AMT_ANNUITY"] / df["AMT_CREDIT"].replace(0, np.nan)
    df["UNVERIFIED_INCOME_RATIO"] = df["AMT_INCOME_TOTAL"] / df["AMT_CREDIT"].replace(0, np.nan)
    df["CODE_GENDER"] = (df["CODE_GENDER"] == "F").astype(int)
    df["NAME_EDUCATION_TYPE"] = df["NAME_EDUCATION_TYPE"].astype("category").cat.codes

    # Optional Relational Join 1: bureau.csv (Verified external credit bureau debt-to-credit ratio)
    bureau_path = os.path.join(RAW_DIR, "bureau.csv")
    if os.path.exists(bureau_path):
        print("[HOME CREDIT] Aggregating bureau.csv...")
        bureau = pd.read_csv(bureau_path, usecols=["SK_ID_CURR", "AMT_CREDIT_SUM", "AMT_CREDIT_SUM_DEBT"])
        bureau_agg = bureau.groupby("SK_ID_CURR", as_index=False).agg(
            BUREAU_SUM=("AMT_CREDIT_SUM", "sum"),
            BUREAU_DEBT=("AMT_CREDIT_SUM_DEBT", "sum")
        )
        bureau_agg["BUREAU_DEBT_CREDIT_RATIO"] = (
            bureau_agg["BUREAU_DEBT"] / bureau_agg["BUREAU_SUM"].replace(0, np.nan)
        ).clip(0.0, 5.0)
        df = df.merge(bureau_agg[["SK_ID_CURR", "BUREAU_DEBT_CREDIT_RATIO"]], on="SK_ID_CURR", how="left")
    else:
        print("[HOME CREDIT] bureau.csv not found; initializing BUREAU_DEBT_CREDIT_RATIO with np.nan...")
        df["BUREAU_DEBT_CREDIT_RATIO"] = np.nan

    # Optional Relational Join 2: installments_payments.csv (Verified past-due payment ratio)
    inst_path = os.path.join(RAW_DIR, "installments_payments.csv")
    if os.path.exists(inst_path):
        print("[HOME CREDIT] Aggregating installments_payments.csv...")
        inst = pd.read_csv(inst_path, usecols=["SK_ID_CURR", "DAYS_INSTALMENT", "DAYS_ENTRY_PAYMENT"])
        inst["IS_LATE"] = (inst["DAYS_ENTRY_PAYMENT"] > inst["DAYS_INSTALMENT"]).astype(float)
        inst_agg = inst.groupby("SK_ID_CURR", as_index=False).agg(
            INST_LATE_PAY_RATIO=("IS_LATE", "mean")
        )
        df = df.merge(inst_agg, on="SK_ID_CURR", how="left")
    else:
        print("[HOME CREDIT] installments_payments.csv not found; initializing INST_LATE_PAY_RATIO with np.nan...")
        df["INST_LATE_PAY_RATIO"] = np.nan

    final_cols = [
        "TARGET",
        "CODE_GENDER", "DAYS_BIRTH", "NAME_EDUCATION_TYPE", "REGION_RATING_CLIENT",
        "AMT_REQ_CREDIT_BUREAU_QRT", "DAYS_LAST_PHONE_CHANGE", "UNVERIFIED_INCOME_RATIO",
        "EXT_SOURCE_1", "EXT_SOURCE_2", "EXT_SOURCE_3", "ANNUITY_CREDIT_RATIO",
        "BUREAU_DEBT_CREDIT_RATIO", "INST_LATE_PAY_RATIO"
    ]
    out_df = df[final_cols].copy()
    for c in final_cols:
        if c != "TARGET":
            med = out_df[c].median()
            out_df[c] = out_df[c].fillna(0.0 if pd.isna(med) else med)

    out_path = os.path.join(PROC_DIR, "home_credit_ready.csv")
    out_df.to_csv(out_path, index=False)
    print(f"[SAVED] Home Credit processed dataset: {out_path} ({len(out_df):,} rows, default rate={out_df['TARGET'].mean():.4f})")
    return True


def prepare_fannie_mae(max_loans=25000, chunksize=250000):
    """
    Streams pipe-delimited Fannie Mae Single-Family Loan Performance files (*.csv or *.txt in data\\raw\\fannie_mae\\)
    and maps them into the longitudinal panel schema required by module2_fannie_mae_pipeline.py:
      loan_id, month, minority_flag, officer_id, ltv, dti, fico, payment_ratio, delinq_months, macro_drift, default_next
    """
    fm_dir = os.path.join(RAW_DIR, "fannie_mae")
    files = sorted(glob.glob(os.path.join(fm_dir, "*.csv")) + glob.glob(os.path.join(fm_dir, "*.txt")))
    if not files:
        print(f"[SKIP] No Fannie Mae files found in: {fm_dir}")
        print("       Place pipe-delimited Fannie Mae Single-Family Performance files (*.csv or *.txt) inside data\\raw\\fannie_mae\\")
        return False

    # Standard Fannie Mae 110-column CAS/SF Performance layout (0-based indices)
    # 1: Loan Identifier | 2: Monthly Reporting Period | 7: Current Actual UPB | 8: Current Loan Delinquency Status
    # 9: Loan Age | 19: Original LTV | 22: Original DTI | 23: Borrower Credit Score at Origination | 30: Property State
    col_indices = [1, 2, 7, 8, 9, 19, 22, 23, 30]
    col_names = ["loan_id", "period", "curr_upb", "delinq_status", "loan_age", "ltv", "dti", "fico", "state"]

    # High-minority / underserved geographic proxy indicator when direct demographic fields are masked
    underserved_states = {"CA", "TX", "FL", "NY", "GA", "IL", "NJ", "MD", "NC", "LA", "MS", "AL", "NM"}

    sampled_ids = set()
    chunks_kept = []

    for fpath in files:
        print(f"[FANNIE MAE] Streaming {os.path.basename(fpath)}...")
        for chunk in pd.read_csv(
            fpath, sep="|", header=None, usecols=col_indices, names=col_names,
            chunksize=chunksize, low_memory=False
        ):
            unique_in_chunk = chunk["loan_id"].dropna().unique()
            for lid in unique_in_chunk:
                if len(sampled_ids) < max_loans:
                    sampled_ids.add(lid)
                else:
                    break
            sub = chunk[chunk["loan_id"].isin(sampled_ids)].copy()
            if not sub.empty:
                chunks_kept.append(sub)

    if not chunks_kept:
        print("[ERROR] No valid rows extracted from Fannie Mae files.")
        return False

    panel = pd.concat(chunks_kept, ignore_index=True)
    panel = panel.sort_values(["loan_id", "loan_age"]).reset_index(drop=True)

    # Numeric hygiene & feature engineering
    panel["delinq_months"] = pd.to_numeric(panel["delinq_status"], errors="coerce").fillna(0).clip(0, 12)
    panel["ltv"] = pd.to_numeric(panel["ltv"], errors="coerce").fillna(78.0).clip(20, 105)
    panel["dti"] = pd.to_numeric(panel["dti"], errors="coerce").fillna(36.0).clip(5, 65)
    panel["fico"] = pd.to_numeric(panel["fico"], errors="coerce").fillna(720.0).clip(500, 850)
    panel["curr_upb"] = pd.to_numeric(panel["curr_upb"], errors="coerce").fillna(0.0)

    # Payment ratio proxy: 1.0 when current, penalized by delinquency status
    panel["payment_ratio"] = np.where(panel["delinq_months"] == 0, 1.0, np.clip(1.0 - 0.25 * panel["delinq_months"], 0.0, 1.0))

    # Next-month 90-day delinquency target (delinq_months_{t+1} >= 3)
    panel["next_delinq"] = panel.groupby("loan_id")["delinq_months"].shift(-1)
    panel = panel.dropna(subset=["next_delinq"]).copy()
    panel["default_next"] = (panel["next_delinq"] >= 3).astype(int)

    # Truncate trajectory after first 90-day default event per loan
    panel["cum_def"] = panel.groupby("loan_id")["default_next"].cumsum()
    panel = panel[(panel["cum_def"] == 0) | ((panel["cum_def"] == 1) & (panel["default_next"] == 1))].copy()

    # Macro drift indicator (post-period median split) and deterministic reviewer/proxy IDs
    med_period = panel["period"].median()
    panel["macro_drift"] = np.where(panel["period"] > med_period, 0.35, 0.0)
    panel["minority_flag"] = panel["state"].isin(underserved_states).astype(int)
    panel["officer_id"] = (pd.util.hash_pandas_object(panel["loan_id"], index=False) % 10).astype(int)
    panel["month"] = panel.groupby("loan_id").cumcount() + 1

    out_cols = [
        "loan_id", "month", "minority_flag", "officer_id",
        "ltv", "dti", "fico", "payment_ratio", "delinq_months", "macro_drift", "default_next"
    ]
    out_panel = panel[out_cols].copy()
    out_path = os.path.join(PROC_DIR, "fannie_mae_ready.csv")
    out_panel.to_csv(out_path, index=False)
    print(f"[SAVED] Fannie Mae processed panel: {out_path} ({len(out_panel):,} loan-months across {out_panel['loan_id'].nunique():,} loans, default rate={out_panel['default_next'].mean():.4f})")
    return True


if __name__ == "__main__":
    os.makedirs(os.path.join(RAW_DIR, "fannie_mae"), exist_ok=True)
    hc_ok = prepare_home_credit()
    fm_ok = prepare_fannie_mae()
    if not hc_ok and not fm_ok:
        print("\n[INFO] Drop your Kaggle Home Credit CSVs into data\\raw\\ and Fannie Mae files into data\\raw\\fannie_mae\\, then re-run this script.")

