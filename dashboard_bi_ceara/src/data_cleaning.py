import pandas as pd
import numpy as np
import re
import unicodedata


def remove_accents(text):
    if not isinstance(text, str):
        return text
    nfkd = unicodedata.normalize("NFKD", text)
    return "".join(c for c in nfkd if not unicodedata.combining(c))


def normalize_column_name(col):
    col = str(col).strip()
    col = col.lower()
    col = remove_accents(col)
    col = re.sub(r"[^a-z0-9_]+", "_", col)
    col = re.sub(r"_+", "_", col)
    col = col.strip("_")
    return col


def clean_numeric_series(series):
    if series is None:
        return None
    if series.empty:
        return series
    series = series.astype(str)
    series = series.str.strip()
    series = series.str.replace("R\\$", "", regex=True)
    series = series.str.replace("%", "", regex=False)
    series = series.str.replace(" ", "", regex=False)
    return pd.to_numeric(series, errors="coerce")


def clean_main_dataframe(df):
    if df is None or df.empty:
        return df

    df = df.copy()
    df.columns = [normalize_column_name(c) for c in df.columns]

    monetary_cols = ["receitas", "despesas", "saldo_orcamentario", "pib_estimado"]
    per_capita_cols = ["receita_per_capita", "despesa_per_capita", "pib_per_capita"]
    percent_cols = ["escolarizacao", "pct_baixa_renda", "participacao", "taxa"]

    for col in df.columns:
        col_lower = col.lower()
        if col_lower == "municipio":
            df[col] = df[col].astype(str).str.strip()
        elif any(k in col_lower for k in monetary_cols):
            df[col] = clean_numeric_series(df[col])
        elif any(k in col_lower for k in per_capita_cols):
            df[col] = clean_numeric_series(df[col])
        elif any(k in col_lower for k in percent_cols):
            df[col] = clean_numeric_series(df[col])
        elif "idh" in col_lower:
            df[col] = clean_numeric_series(df[col])
        elif "mortalidade" in col_lower:
            df[col] = clean_numeric_series(df[col])
        elif "populacao" in col_lower or "densidade" in col_lower:
            df[col] = clean_numeric_series(df[col])
        elif "area" in col_lower:
            df[col] = clean_numeric_series(df[col])
        elif "salario" in col_lower:
            df[col] = clean_numeric_series(df[col])

    return df


def find_column(df, candidates, allow_missing=True):
    for candidate in candidates:
        for col in df.columns:
            if candidate.lower() in col.lower():
                return col
    if allow_missing:
        return None
    raise KeyError(f"Nenhuma coluna encontrada para: {candidates}")


def get_value_safe(row, candidates):
    if row is None:
        return None
    for c in candidates:
        if c in row.index:
            val = row[c]
            if pd.notna(val):
                return val
    return None
