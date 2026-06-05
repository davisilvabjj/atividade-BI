import pandas as pd
import numpy as np
from .data_cleaning import find_column, get_value_safe


def compute_kpis(df):
    if df is None or df.empty:
        return {}

    kpis = {}

    n_municipios = len(df)
    kpis["numero_municipios"] = n_municipios

    pop_col = find_column(df, ["populacao_estimada", "populacao_censo"])
    if pop_col:
        pop_total = df[pop_col].sum()
        kpis["populacao_total"] = pop_total
    else:
        kpis["populacao_total"] = None

    pib_col = find_column(df, ["pib_estimado"])
    if pib_col:
        pib_total = df[pib_col].sum()
        kpis["pib_total"] = pib_total
        if pop_col:
            kpis["pib_per_capita_medio"] = pib_total / df[pop_col].sum() if df[pop_col].sum() > 0 else None
        else:
            kpis["pib_per_capita_medio"] = None
    else:
        kpis["pib_total"] = None
        kpis["pib_per_capita_medio"] = None

    idh_col = find_column(df, ["idhm", "idh"])
    if idh_col:
        idh_vals = df[idh_col].dropna()
        kpis["idh_medio"] = idh_vals.mean() if len(idh_vals) > 0 else None
    else:
        kpis["idh_medio"] = None

    esc_col = find_column(df, ["escolarizacao"])
    if esc_col:
        esc_vals = df[esc_col].dropna()
        kpis["escolarizacao_media"] = esc_vals.mean() if len(esc_vals) > 0 else None
    else:
        kpis["escolarizacao_media"] = None

    mort_col = find_column(df, ["mortalidade_infantil"])
    if mort_col:
        mort_vals = df[mort_col].dropna()
        kpis["mortalidade_infantil_media"] = mort_vals.mean() if len(mort_vals) > 0 else None
    else:
        kpis["mortalidade_infantil_media"] = None

    sal_col = find_column(df, ["salario_medio"])
    if sal_col:
        sal_vals = df[sal_col].dropna()
        kpis["salario_medio_medio"] = sal_vals.mean() if len(sal_vals) > 0 else None
    else:
        kpis["salario_medio_medio"] = None

    baixa_renda_col = find_column(df, ["baixa_renda", "pct_baixa_renda"])
    if baixa_renda_col:
        br_vals = df[baixa_renda_col].dropna()
        kpis["baixa_renda_media"] = br_vals.mean() if len(br_vals) > 0 else None
    else:
        kpis["baixa_renda_media"] = None

    mun_col = find_column(df, ["municipio"])
    area_col = find_column(df, ["area"])
    if mun_col:
        kpis["maior_pib_municipio"] = _get_max_row(df, pib_col, mun_col) if pib_col else None
        kpis["maior_pib_per_capita_municipio"] = _get_max_row(df, find_column(df, ["pib_per_capita"]), mun_col)
        kpis["maior_populacao_municipio"] = _get_max_row(df, pop_col, mun_col) if pop_col else None
        kpis["maior_area_municipio"] = _get_max_row(df, area_col, mun_col) if area_col else None

    return kpis


def _get_max_row(df, value_col, name_col):
    if value_col is None or name_col is None:
        return None
    if value_col not in df.columns:
        return None
    idx = df[value_col].idxmax()
    if pd.isna(idx):
        return None
    row = df.loc[idx]
    return {"municipio": str(row[name_col]), "valor": row[value_col]}


def compute_fortaleza_metrics(df, fortaleza_df, pib_col):
    if df is None or df.empty:
        return {}

    mun_col = find_column(df, ["municipio"])
    if mun_col is None:
        return {}

    fortaleza_mask = df[mun_col].str.strip().str.lower() == "fortaleza"
    if not fortaleza_mask.any():
        return {}

    fortaleza_row = df[fortaleza_mask].iloc[0]

    metrics = {}
    pop_col = find_column(df, ["populacao_estimada", "populacao_censo"])

    if pop_col:
        metrics["populacao_fortaleza"] = fortaleza_row[pop_col]
        pop_total = df[pop_col].sum()
        if pop_total > 0:
            metrics["pop_fortaleza_pct"] = (fortaleza_row[pop_col] / pop_total) * 100

    if pib_col:
        metrics["pib_fortaleza"] = fortaleza_row[pib_col]
        pib_total = df[pib_col].sum()
        if pib_total > 0:
            metrics["pib_fortaleza_pct"] = (fortaleza_row[pib_col] / pib_total) * 100

    idh_col = find_column(df, ["idhm", "idh"])
    if idh_col:
        metrics["idh_fortaleza"] = fortaleza_row[idh_col]

    esc_col = find_column(df, ["escolarizacao"])
    if esc_col:
        metrics["escolarizacao_fortaleza"] = fortaleza_row[esc_col]

    return metrics


def compute_insights(df, kpis, fortaleza_metrics):
    insights = []

    if not df.empty and kpis:
        mun_col = find_column(df, ["municipio"])
        pib_col = find_column(df, ["pib_estimado"])
        pib_pc_col = find_column(df, ["pib_per_capita"])
        idh_col = find_column(df, ["idhm", "idh"])
        pop_col = find_column(df, ["populacao_estimada", "populacao_censo"])
        baixa_renda_col = find_column(df, ["baixa_renda", "pct_baixa_renda"])

        if pib_pc_col and mun_col:
            df_sorted = df.dropna(subset=[pib_pc_col]).sort_values(pib_pc_col, ascending=False)
            if len(df_sorted) >= 2:
                top = df_sorted.iloc[0]
                bottom = df_sorted.iloc[-1]
                ratio = top[pib_pc_col] / bottom[pib_pc_col] if bottom[pib_pc_col] > 0 else 0
                insights.append(
                    f"A diferenca entre o maior PIB per capita ({top[mun_col]}: "
                    f"R$ {top[pib_pc_col]:,.2f}) e o menor ({bottom[mun_col]}: "
                    f"R$ {bottom[pib_pc_col]:,.2f}) e de {ratio:.1f}x, "
                    f"revelando forte desigualdade economica entre os municipios cearenses."
                )

        if pib_col and mun_col:
            df_sorted = df.dropna(subset=[pib_col]).sort_values(pib_col, ascending=False)
            top10 = df_sorted.head(10)
            top10_pib = top10[pib_col].sum()
            total_pib = kpis.get("pib_total", 0)
            if total_pib and total_pib > 0:
                pct = (top10_pib / total_pib) * 100
                insights.append(
                    f"Os 10 maiores municipios concentram {pct:.1f}% do PIB total do Ceara. "
                    f"Apenas {top10.iloc[0][mun_col]} responde por "
                    f"{(top10.iloc[0][pib_col]/total_pib)*100:.1f}% da economia estadual."
                )

        if idh_col:
            df_idh = df.dropna(subset=[idh_col])
            abaixo_0600 = (df_idh[idh_col] < 0.600).sum()
            if abaixo_0600 > 0:
                pct_abaixo = (abaixo_0600 / len(df_idh)) * 100
                insights.append(
                    f"{abaixo_0600} municipios ({pct_abaixo:.1f}% do total) possuem IDHM abaixo de 0,600, "
                    f"indicando desafios significativos de desenvolvimento humano em parte do estado."
                )

        if pop_col:
            total_pop = kpis.get("populacao_total", 0)
            if total_pop:
                insights.append(
                    f"A populacao total estimada do Ceara e de aproximadamente "
                    f"{total_pop/1_000_000:,.2f} milhoes de habitantes, "
                    f"distribuidos em 184 municipios."
                )

        if "pop_fortaleza_pct" in fortaleza_metrics and "pib_fortaleza_pct" in fortaleza_metrics:
            insights.append(
                f"Fortaleza concentra {fortaleza_metrics['pib_fortaleza_pct']:.1f}% do PIB do Ceara "
                f"com {fortaleza_metrics['pop_fortaleza_pct']:.1f}% da populacao, "
                f"evidenciando seu papel como motor economico do estado."
            )

        if baixa_renda_col:
            br_mean = df[baixa_renda_col].dropna().mean()
            insights.append(
                f"Em media, {br_mean:.1f}% da populacao dos municipios cearenses "
                f"vivia com renda de ate 1/2 salario minimo (Censo 2010), "
                f"apontando para a persistencia de vulnerabilidade economica."
            )

    insights.append(
        "A analise com Business Intelligence permite identificar padroes e desigualdades regionais, "
        "oferecendo subsidios para politicas publicas focadas em desenvolvimento economico, "
        "educacao, saude e reducao das disparidades entre os municipios do Ceara."
    )

    return insights
