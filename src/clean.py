"""
clean.py — Data Cleaning Step

Reads raw CSV from data/raw/, applies cleaning transformations,
and saves the result to data/cleaned/.

Design principle: raw data is NEVER modified. This script always
reads from raw/ and writes to cleaned/. That way you can always
re-run from scratch.
"""

import pandas as pd
from pathlib import Path

# ── Paths ─────────────────────────────────────────────────────
RAW_PATH = Path("data/raw/dataset.csv")
CLEAN_PATH = Path("data/cleaned/dataset_clean.csv")


def load_raw(path: Path) -> pd.DataFrame:
    """Load the raw dataset."""
    print(f"Loading raw data from {path}...")
    df = pd.read_csv(path)
    print(f"  Shape: {df.shape}")
    return df


def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Lowercase column names, replace spaces with underscores."""
    df.columns = (
        df.columns
        .str.lower()
        .str.strip()
        .str.replace(r'\s+', '_', regex=True)
        .str.replace(r'[^a-z0-9_]', '', regex=True)
    )
    print(f"  Columns standardized: {df.columns.tolist()}")
    return df


def handle_nulls(df: pd.DataFrame) -> pd.DataFrame:
    """
    Handle missing values with deliberate strategy:
    - Numeric columns: fill with median (robust to outliers)
    - String columns: fill with 'Unknown'
    - Apply target/key-specific row filtering in a dataset-specific step
    """
    null_counts = df.isnull().sum()
    if null_counts.sum() == 0:
        print("  No null values found.")
        return df

    print(f"  Nulls found:\n{null_counts[null_counts > 0]}")

    numeric_cols = df.select_dtypes(include='number').columns
    string_cols = df.select_dtypes(include='object').columns

    df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].median())
    df[string_cols] = df[string_cols].fillna('Unknown')

    print(f"  Nulls after cleaning: {df.isnull().sum().sum()}")
    return df


def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """Remove exact duplicate rows."""
    n_before = len(df)
    df = df.drop_duplicates()
    n_removed = n_before - len(df)
    print(f"  Duplicates removed: {n_removed}")
    return df


def fix_dtypes(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cast columns to correct types.
    Customize this section for your specific dataset.
    """
    # Example: parse date columns
    date_cols = [col for col in df.columns if 'date' in col]
    for col in date_cols:
        df[col] = pd.to_datetime(df[col], errors='coerce')
        print(f"  Parsed {col} as datetime")

    return df


def save_cleaned(df: pd.DataFrame, path: Path) -> None:
    """Save cleaned DataFrame to CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    print(f"\nCleaned data saved to {path}")
    print(f"Final shape: {df.shape}")


def clean_pipeline(raw_path: Path = RAW_PATH, clean_path: Path = CLEAN_PATH) -> pd.DataFrame:
    """Run the full cleaning pipeline."""
    print("=" * 50)
    print("CLEANING PIPELINE")
    print("=" * 50)

    df = load_raw(raw_path)
    df = standardize_columns(df)
    df = handle_nulls(df)
    df = remove_duplicates(df)
    df = fix_dtypes(df)
    save_cleaned(df, clean_path)

    print("\nCleaning complete ✓")
    return df


if __name__ == "__main__":
    clean_pipeline()
