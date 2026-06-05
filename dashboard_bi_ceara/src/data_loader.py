import pandas as pd
from pathlib import Path
import streamlit as st


@st.cache_data
def load_all_csvs(data_dir="data"):
    data_path = Path(data_dir)

    if not data_path.exists():
        return {}, "Pasta 'data/' nao encontrada. Certifique-se de que os arquivos CSV estao em 'dashboard_bi_ceara/data/'."

    csv_files = sorted(data_path.glob("*.csv"))
    if not csv_files:
        return {}, "Nenhum arquivo CSV encontrado na pasta 'data/'. Verifique se os arquivos foram copiados."

    dataframes = {}
    for f in csv_files:
        try:
            df = pd.read_csv(f, encoding="utf-8")
        except UnicodeDecodeError:
            try:
                df = pd.read_csv(f, encoding="latin-1")
            except Exception:
                df = pd.read_csv(f, encoding="utf-8", errors="replace")
        except Exception as e:
            st.warning(f"Erro ao ler {f.name}: {e}")
            continue

        name = f.stem.lower()
        dataframes[name] = df

    return dataframes, None


def get_dataframe(dataframes, keywords, verbose=True):
    for kw in keywords:
        for name, df in dataframes.items():
            if kw in name:
                return df

    if verbose:
        st.warning(f"Nenhum DataFrame encontrado com palavras-chave: {keywords}")

    return None
