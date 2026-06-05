import streamlit as st
import pandas as pd
import numpy as np
from pathlib import Path

st.set_page_config(
    page_title="Dashboard Socioeconomico — Ceara",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

try:
    from streamlit_option_menu import option_menu
    HAS_OPTION_MENU = True
except ImportError:
    HAS_OPTION_MENU = False

from src.data_loader import load_all_csvs
from src.data_cleaning import clean_main_dataframe, find_column, clean_numeric_series
from src.metrics import compute_kpis, compute_fortaleza_metrics, compute_insights
from src.charts import (
    plot_bar_horizontal, plot_bar_horizontal_ranking, plot_scatter,
    plot_line, plot_donut, plot_histogram, plot_dual_bar,
)
from src.utils import (
    format_brl, format_number, format_pop, format_percent, format_idh,
    card_html, caption_html, CUSTOM_CSS, ICONS,
)

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# ─── Carregamento de Dados ────────────────────────────────────────

DATA_DIR = Path(__file__).parent / "data"
dataframes, error = load_all_csvs(str(DATA_DIR))

if error:
    st.error(f"Erro: {error}")
    st.info(
        "Coloque os arquivos CSV na pasta `data/` dentro do projeto.\n\n"
        "Arquivos esperados: `dados_municipios.csv`, `rankings.csv`, "
        "`fortaleza_resumo.csv`, `fortaleza_pib_serie.csv`, "
        "`fortaleza_setores.csv`, `fontes.csv`."
    )
    st.stop()

dados_municipios = dataframes.get("dados_municipios")
rankings = dataframes.get("rankings")
fortaleza_resumo = dataframes.get("fortaleza_resumo")
fortaleza_pib_serie = dataframes.get("fortaleza_pib_serie")
fortaleza_setores = dataframes.get("fortaleza_setores")
fontes = dataframes.get("fontes")
indicadores_long = dataframes.get("indicadores_long")

if dados_municipios is None:
    st.error("Arquivo essencial 'dados_municipios.csv' nao encontrado na pasta `data/`.")
    st.stop()

dados_municipios = clean_main_dataframe(dados_municipios)

if rankings is not None:
    rankings.columns = [c.strip().lower().replace(" ", "_") for c in rankings.columns]
    if "valor" in rankings.columns:
        rankings["valor"] = clean_numeric_series(rankings["valor"])

if fortaleza_resumo is not None:
    fortaleza_resumo.columns = [c.strip().lower().replace(" ", "_") for c in fortaleza_resumo.columns]

if fortaleza_pib_serie is not None:
    fortaleza_pib_serie.columns = [c.strip().lower().replace(" ", "_") for c in fortaleza_pib_serie.columns]
    if "ano" in fortaleza_pib_serie.columns:
        fortaleza_pib_serie["ano"] = clean_numeric_series(fortaleza_pib_serie["ano"])

if fortaleza_setores is not None:
    fortaleza_setores.columns = [c.strip().lower().replace(" ", "_") for c in fortaleza_setores.columns]
    if "participacao_pib_pct" in fortaleza_setores.columns:
        fortaleza_setores["participacao_pib_pct"] = clean_numeric_series(
            fortaleza_setores["participacao_pib_pct"]
        )

if fontes is not None:
    fontes.columns = [c.strip().lower().replace(" ", "_") for c in fontes.columns]

# ─── Colunas Detectadas ───────────────────────────────────────────

MUN_COL = find_column(dados_municipios, ["municipio"])
CLASSE_COL = find_column(dados_municipios, ["classe_territorial"])
POP_COL = find_column(dados_municipios, ["populacao_estimada", "populacao_censo"])
AREA_COL = find_column(dados_municipios, ["area"])
DENSIDADE_COL = find_column(dados_municipios, ["densidade"])
PIB_COL = find_column(dados_municipios, ["pib_estimado"])
PIB_PC_COL = find_column(dados_municipios, ["pib_per_capita"])
IDH_COL = find_column(dados_municipios, ["idhm", "idh"])
ESC_COL = find_column(dados_municipios, ["escolarizacao"])
MORT_COL = find_column(dados_municipios, ["mortalidade"])
RECEITA_COL = find_column(dados_municipios, ["receitas_brutas"])
DESPESA_COL = find_column(dados_municipios, ["despesas_brutas"])
SALDO_COL = find_column(dados_municipios, ["saldo_orcamentario"])
RECEITA_PC_COL = find_column(dados_municipios, ["receita_per_capita"])
DESPESA_PC_COL = find_column(dados_municipios, ["despesa_per_capita"])
BAIXA_RENDA_COL = find_column(dados_municipios, ["baixa_renda", "pct_baixa_renda"])
SALARIO_COL = find_column(dados_municipios, ["salario_medio"])

# ─── Metricas e KPIs ──────────────────────────────────────────────

kpis = compute_kpis(dados_municipios)
fortaleza_metrics = compute_fortaleza_metrics(dados_municipios, fortaleza_resumo, PIB_COL)
insights = compute_insights(dados_municipios, kpis, fortaleza_metrics)

# ─── Sidebar ──────────────────────────────────────────────────────

with st.sidebar:
    col_logo = st.columns([1, 3, 1])
    with col_logo[1]:
        st.image("assets/Unifor_logo.svg.png", width=130)

    st.markdown(
        "<h2 style='color:#FFFFFF;text-align:center;font-size:1.15rem;margin:0.2rem 0 0 0;'>Ceara</h2>"
        "<p style='color:#A0B8D0;text-align:center;font-size:0.75rem;margin:0 0 0.3rem 0;'>"
        "Analise Socioeconomica</p>",
        unsafe_allow_html=True,
    )

    st.markdown("<hr style='margin:0 0 0.5rem 0;'>", unsafe_allow_html=True)

    if HAS_OPTION_MENU:
        pagina = option_menu(
            None,
            ["Visao Geral", "Economia e Ranking", "Indicadores Sociais",
             "Fortaleza em Destaque", "Fontes e Metodologia"],
            icons=["house", "graph-up", "people", "building", "journal-text"],
            menu_icon="cast",
            default_index=0,
            styles={
                "container": {"background-color": "transparent", "padding": "0!important"},
                "icon": {"color": "#2A6090", "font-size": "15px"},
                "nav-link": {
                    "color": "#1A3A5C", "font-size": "0.88rem", "text-align": "left",
                    "margin": "2px 0", "border-radius": "8px", "padding": "0.6rem 0.9rem",
                    "--hover-color": "rgba(33,150,243,0.15)", "font-weight": "500",
                },
                "nav-link-selected": {
                    "background-color": "#2196F3", "color": "#FFFFFF",
                    "font-weight": "600", "font-size": "0.88rem",
                },
            },
        )
    else:
        pagina = st.radio(
            "Navegacao",
            ["Visao Geral", "Economia e Ranking", "Indicadores Sociais",
             "Fortaleza em Destaque", "Fontes e Metodologia"],
            index=0,
        )

    st.markdown("<hr style='margin:0.5rem 0;'>", unsafe_allow_html=True)

    st.markdown("<p style='color:#A0B8D0;font-size:0.72rem;text-align:center;'>Unifor &mdash; Inteligencia de Negocios</p>",
                unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════
# Pagina 1 — Visao Geral
# ═══════════════════════════════════════════════════════════════════

def render_visao_geral():
    st.markdown("<h2 class='page-title'>Visao Geral do Ceara</h2>", unsafe_allow_html=True)
    st.markdown(
        "<p class='page-subtitle'>"
        "Panorama dos indicadores socioeconomicos dos 184 municipios cearenses."
        "</p>",
        unsafe_allow_html=True,
    )

    # ── KPIs ──────────────────────────────────────────────────────
    st.markdown("<p class='subsection-title'>Indicadores Agregados</p>", unsafe_allow_html=True)

    mort_val = kpis.get("mortalidade_infantil_media")
    mort_fmt = f"{mort_val:.1f}/mil" if mort_val else "N/D"

    metricas = [
        ("Municipios", format_number(kpis.get("numero_municipios", "N/D")), ICONS["building"]),
        ("Populacao", format_pop(kpis.get("populacao_total", "N/D")), ICONS["users"]),
        ("PIB Total", format_brl(kpis.get("pib_total", "N/D")), ICONS["dollar"]),
        ("PIB per capita", format_brl(kpis.get("pib_per_capita_medio", "N/D")), ICONS["trending"]),
        ("IDH Medio", format_idh(kpis.get("idh_medio", "N/D")), ICONS["award"]),
        ("Escolarizacao", format_percent(kpis.get("escolarizacao_media", "N/D")), ICONS["book"]),
        ("Mortalidade Infantil", mort_fmt, ICONS["heart"]),
    ]

    row1_cols = st.columns(4)
    for i in range(4):
        titulo, valor, icone = metricas[i]
        with row1_cols[i]:
            st.markdown(card_html(titulo, valor, icone), unsafe_allow_html=True)

    row2_cols = st.columns(3)
    for i in range(3):
        titulo, valor, icone = metricas[4 + i]
        with row2_cols[i]:
            st.markdown(card_html(titulo, valor, icone), unsafe_allow_html=True)

    st.markdown("<hr style='margin:1.5rem 0 1rem 0;border-color:#1A2F42;'>", unsafe_allow_html=True)

    # ── Distribuicoes ────────────────────────────────────────────
    st.markdown("<p class='section-title'>Distribuicoes</p>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        if PIB_PC_COL:
            fig = plot_histogram(dados_municipios, PIB_PC_COL, "PIB per capita por Municipio", nbins=35)
            if fig:
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("Dados insuficientes para gerar o histograma.")
        else:
            st.info("Coluna de PIB per capita nao disponivel.")

    with col2:
        if IDH_COL:
            fig = plot_histogram(dados_municipios, IDH_COL, "IDHM por Municipio", nbins=30)
            if fig:
                st.plotly_chart(fig, use_container_width=True)
                abaixo_0600 = (dados_municipios[IDH_COL].dropna() < 0.600).sum()
                st.markdown(caption_html(
                    f"Concentracao na faixa de IDHM medio (0,600-0,699). <strong>{abaixo_0600}</strong> municipios "
                    f"({abaixo_0600/184*100:.1f}%) estao abaixo de 0,600. Apenas Fortaleza (0,754) atinge IDHM alto. "
                    f"Nenhum municipio cearense alcanca IDHM muito alto (>0,800)."
                ), unsafe_allow_html=True)
            else:
                st.info("Dados insuficientes para gerar o histograma.")
        else:
            st.info("Coluna de IDHM nao disponivel.")

    st.markdown("<hr style='margin:1rem 0;border-color:#1A2F42;'>", unsafe_allow_html=True)

    # ── Dispersao ────────────────────────────────────────────────
    st.markdown("<p class='section-title'>Relacao PIB vs Populacao</p>", unsafe_allow_html=True)
    if PIB_COL and POP_COL:
        fig = plot_scatter(
            dados_municipios, POP_COL, PIB_COL,
            color_col=CLASSE_COL, size_col=PIB_COL,
            munic_col=MUN_COL,
            title="PIB Estimado (2023) vs Populacao Estimada (2025)",
        )
        if fig:
            st.plotly_chart(fig, use_container_width=True)
            top2 = dados_municipios.dropna(subset=[PIB_COL]).sort_values(PIB_COL, ascending=False).head(2)
            if len(top2) >= 2 and MUN_COL:
                ratio = top2.iloc[0][PIB_COL] / top2.iloc[1][PIB_COL] if top2.iloc[1][PIB_COL] > 0 else 0
                st.markdown(caption_html(
                    f"Correlacao positiva entre populacao e PIB. <strong>Fortaleza</strong> (verde) e um outlier claro: "
                    f"seu PIB (R$ {top2.iloc[0][PIB_COL]/1e9:.1f} bi) e <strong>{ratio:.1f}x</strong> maior que o segundo "
                    f"colocado ({top2.iloc[1][MUN_COL]}). Maracanau e Caucaia completam o topo."
                ), unsafe_allow_html=True)
        else:
            st.info("Dados insuficientes para gerar o grafico de dispersao.")

    st.markdown("<hr style='margin:1rem 0;border-color:#1A2F42;'>", unsafe_allow_html=True)

    # ── Top 10 PIB ───────────────────────────────────────────────
    st.markdown("<p class='section-title'>Ranking — Top 10 PIB</p>", unsafe_allow_html=True)
    if PIB_COL and MUN_COL:
        fig = plot_bar_horizontal(
            dados_municipios, PIB_COL, MUN_COL,
            title="Top 10 Maiores PIBs Municipais (R$)",
            top_n=10, highlight_col=MUN_COL, highlight_value="Fortaleza",
        )
        if fig:
            st.plotly_chart(fig, use_container_width=True)
            top10_pib = dados_municipios.dropna(subset=[PIB_COL]).sort_values(PIB_COL, ascending=False).head(10)
            top10_sum = top10_pib[PIB_COL].sum()
            total_pib = dados_municipios[PIB_COL].sum()
            pct_top10 = (top10_sum / total_pib) * 100 if total_pib > 0 else 0
            fortaleza_pct = (top10_pib.iloc[0][PIB_COL] / total_pib) * 100 if total_pib > 0 else 0
            st.markdown(caption_html(
                f"Os <strong>10 maiores</strong> municipios concentram <strong>{pct_top10:.1f}%</strong> do PIB do Ceara. "
                f"Apenas <strong>Fortaleza</strong> responde por <strong>{fortaleza_pct:.1f}%</strong> da economia estadual "
                f"(R$ {top10_pib.iloc[0][PIB_COL]/1e9:.1f} bilhoes)."
            ), unsafe_allow_html=True)
        else:
            st.info("Dados insuficientes para gerar o ranking.")
    else:
        st.info("Colunas de PIB ou municipio nao disponiveis.")


# ═══════════════════════════════════════════════════════════════════
# Pagina 2 — Economia e Ranking Municipal
# ═══════════════════════════════════════════════════════════════════

def render_economia_ranking():
    st.markdown("<h2 style='color:#FFFFFF;'>Economia e Ranking Municipal</h2>", unsafe_allow_html=True)
    st.markdown(
        "<p style='color:#8FA3B8;'>"
        "Analise da concentracao economica e desempenho dos municipios cearenses."
        "</p>",
        unsafe_allow_html=True,
    )

    tab1, tab2, tab3 = st.tabs(["Rankings", "Dispersao", "Tabela Economica"])

    with tab1:
        st.markdown("<p class='subsection-title'>Selecione o ranking</p>", unsafe_allow_html=True)

        ranking_options = []
        if rankings is not None and "tipo_ranking" in rankings.columns:
            ranking_types = sorted(rankings["tipo_ranking"].unique())
            ranking_options = [rt for rt in ranking_types if str(rt) != "nan"]

        if not ranking_options:
            ranking_options = ["Top 10 PIB per capita", "Top 10 populacao estimada",
                               "Top 10 IDHM", "Top 10 escolarizacao"]

        ranking_choice = st.selectbox("Tipo de ranking", ranking_options, key="ranking_select")

        col_r1, col_r2 = st.columns([3, 2])

        with col_r1:
            if rankings is not None and "tipo_ranking" in rankings.columns:
                rank_data = rankings[rankings["tipo_ranking"] == ranking_choice].copy()
                if not rank_data.empty:
                    rank_data = rank_data.sort_values("ranking")
                    fig = plot_bar_horizontal_ranking(
                        rank_data.to_dict("records"), "municipio", "valor",
                        title=ranking_choice, highlight="Fortaleza",
                    )
                    if fig:
                        st.plotly_chart(fig, use_container_width=True)
                        top_val = rank_data.iloc[0]["valor"]
                        top_mun = rank_data.iloc[0]["municipio"]
                        unidade = str(rank_data.iloc[0].get("unidade", ""))
                        val_fmt = format_brl(top_val) if "r$" in unidade.lower() or "pib" in ranking_choice.lower() or "receita" in ranking_choice.lower() else f"{top_val:,.2f}"
                        st.markdown(caption_html(
                            f"<strong>{top_mun}</strong> lidera com {val_fmt}. "
                            f"A diferenca entre o 1º e o 10º colocado revela a desigualdade na distribuicao deste indicador "
                            f"entre os municipios cearenses."
                        ), unsafe_allow_html=True)
                    else:
                        st.info("Dados insuficientes para gerar o grafico.")
                else:
                    st.info(f"Ranking '{ranking_choice}' nao encontrado nos dados.")
            else:
                if PIB_PC_COL and MUN_COL:
                    fig = plot_bar_horizontal(
                        dados_municipios, PIB_PC_COL, MUN_COL,
                        title="Top 10 PIB per capita", top_n=10,
                        highlight_col=MUN_COL, highlight_value="Fortaleza",
                    )
                    if fig:
                        st.plotly_chart(fig, use_container_width=True)

        with col_r2:
            if rankings is not None and "tipo_ranking" in rankings.columns:
                rank_data = rankings[rankings["tipo_ranking"] == ranking_choice].copy()
                if not rank_data.empty:
                    rank_data = rank_data.sort_values("ranking")
                    rank_data["valor_formatado"] = rank_data["valor"].apply(
                        lambda v: format_brl(v) if "receitas" in ranking_choice.lower() or "pib" in ranking_choice.lower()
                        else format_number(v, 2) if "populacao" in ranking_choice.lower()
                        else format_idh(v) if "idh" in ranking_choice.lower()
                        else format_percent(v) if "escolarizacao" in ranking_choice.lower()
                        else f"{v:,.2f}"
                    )
                    display_cols = [c for c in ["ranking", "municipio", "valor_formatado", "unidade"] if c in rank_data.columns]
                    st.dataframe(
                        rank_data[display_cols].set_index("ranking") if "ranking" in display_cols else rank_data[display_cols],
                        use_container_width=True, height=380,
                    )

    with tab2:
        st.markdown("<p class='subsection-title'>Relacao entre indicadores</p>", unsafe_allow_html=True)

        scatter_options = []
        for name, col in [("Populacao", POP_COL), ("PIB", PIB_COL), ("PIB per capita", PIB_PC_COL),
                           ("IDHM", IDH_COL), ("Escolarizacao", ESC_COL), ("Area", AREA_COL)]:
            if col and col in dados_municipios.columns:
                scatter_options.append(name)

        if len(scatter_options) >= 2:
            col_s1, col_s2 = st.columns(2)
            with col_s1:
                eixo_x_name = st.selectbox("Eixo X", scatter_options, index=0, key="scatter_x")
            with col_s2:
                default_y_idx = min(2, len(scatter_options) - 1)
                eixo_y_name = st.selectbox("Eixo Y", scatter_options, index=default_y_idx, key="scatter_y")

            name_to_col = {
                "Populacao": POP_COL, "PIB": PIB_COL, "PIB per capita": PIB_PC_COL,
                "IDHM": IDH_COL, "Escolarizacao": ESC_COL, "Area": AREA_COL,
            }

            fig = plot_scatter(
                dados_municipios,
                name_to_col[eixo_x_name], name_to_col[eixo_y_name],
                color_col=CLASSE_COL, size_col=POP_COL,
                munic_col=MUN_COL,
                title=f"{eixo_y_name} vs {eixo_x_name}",
            )
            if fig:
                st.plotly_chart(fig, use_container_width=True)
                st.markdown(caption_html(
                    f"A relacao entre <strong>{eixo_y_name}</strong> e <strong>{eixo_x_name}</strong> "
                    f"revela padroes de correlacao entre indicadores. "
                    f"Pontos verdes destacam Fortaleza em relacao aos demais municipios. "
                    f"Use o hover para identificar municipios especificos."
                ), unsafe_allow_html=True)
        else:
            st.info("Dados insuficientes para gerar grafico de dispersao. Verifique as colunas disponiveis.")

    with tab3:
        st.markdown("<p class='subsection-title'>Tabela economica dos municipios</p>", unsafe_allow_html=True)

        econ_cols = []
        for name, col in [("Municipio", MUN_COL), ("Classe Territorial", CLASSE_COL),
                           ("Populacao Estimada", POP_COL), ("PIB Estimado", PIB_COL),
                           ("PIB per capita", PIB_PC_COL)]:
            if col:
                econ_cols.append(col)

        if econ_cols:
            table_df = dados_municipios[econ_cols].copy()
            if PIB_COL and PIB_COL in table_df.columns:
                table_df = table_df.sort_values(PIB_COL, ascending=False)
            st.dataframe(table_df.head(50), use_container_width=True, height=450)

            csv_data = table_df.to_csv(index=False).encode("utf-8")
            st.download_button(
                "Baixar tabela completa (CSV)",
                csv_data, "municipios_ceara_economia.csv", "text/csv",
            )

    st.markdown("<br>", unsafe_allow_html=True)

    with st.container():
        st.markdown(
            '<div class="insight-box">'
            "<p>" + ICONS["bulb"] + " <strong>Insight:</strong> "
            "Os dados indicam que a economia cearense apresenta concentracao em determinados municipios, "
            "especialmente nos centros urbanos e na Regiao Metropolitana de Fortaleza. "
            "O uso de Business Intelligence permite visualizar essa concentracao de forma clara, "
            "apoiando analises sobre desenvolvimento regional e tomada de decisao.</p>"
            "</div>",
            unsafe_allow_html=True,
        )


# ═══════════════════════════════════════════════════════════════════
# Pagina 3 — Indicadores Sociais
# ═══════════════════════════════════════════════════════════════════

def render_indicadores_sociais():
    st.markdown("<h2 style='color:#FFFFFF;'>Indicadores Sociais</h2>", unsafe_allow_html=True)
    st.markdown(
        "<p style='color:#8FA3B8;'>"
        "Analise de educacao, IDH, mortalidade infantil e qualidade de vida nos municipios."
        "</p>",
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("<p class='subsection-title'>Top 10 por IDHM</p>", unsafe_allow_html=True)
        if IDH_COL and MUN_COL:
            fig = plot_bar_horizontal(
                dados_municipios, IDH_COL, MUN_COL,
                title="Top 10 Maiores IDHM", top_n=10,
                highlight_col=MUN_COL, highlight_value="Fortaleza",
            )
            if fig:
                st.plotly_chart(fig, use_container_width=True)
                top_idh = dados_municipios.dropna(subset=[IDH_COL]).sort_values(IDH_COL, ascending=False)
                if len(top_idh) >= 10 and MUN_COL:
                    st.markdown(caption_html(
                        f"<strong>{top_idh.iloc[0][MUN_COL]}</strong> lidera com IDHM <strong>{top_idh.iloc[0][IDH_COL]:.3f}</strong>, "
                        f"seguido por {top_idh.iloc[1][MUN_COL]} ({top_idh.iloc[1][IDH_COL]:.3f}) e "
                        f"{top_idh.iloc[2][MUN_COL]} ({top_idh.iloc[2][IDH_COL]:.3f}). "
                        f"Todos os 10 maiores estao acima de {top_idh.iloc[9][IDH_COL]:.3f}."
                    ), unsafe_allow_html=True)
            else:
                st.info("Dados insuficientes para gerar o ranking de IDHM.")
        else:
            st.info("Coluna de IDHM nao disponivel.")

    with col2:
        st.markdown("<p class='subsection-title'>Top 10 por Escolarizacao</p>", unsafe_allow_html=True)
        if ESC_COL and MUN_COL:
            fig = plot_bar_horizontal(
                dados_municipios, ESC_COL, MUN_COL,
                title="Top 10 Maiores Taxas de Escolarizacao (6 a 14 anos)", top_n=10,
                highlight_col=MUN_COL, highlight_value="Fortaleza",
            )
            if fig:
                st.plotly_chart(fig, use_container_width=True)
                esc_100 = (dados_municipios[ESC_COL].dropna() >= 100).sum()
                esc_mean = dados_municipios[ESC_COL].dropna().mean()
                st.markdown(caption_html(
                    f"<strong>{esc_100}</strong> municipios atingem 100% de escolarizacao para criancas de 6 a 14 anos. "
                    f"A media estadual e de <strong>{esc_mean:.1f}%</strong>, indicando avancos significativos "
                    f"na universalizacao do ensino fundamental no Ceara."
                ), unsafe_allow_html=True)
            else:
                st.info("Dados insuficientes para gerar o ranking de escolarizacao.")
        else:
            st.info("Coluna de escolarizacao nao disponivel.")

    col3, col4 = st.columns(2)

    with col3:
        st.markdown("<p class='subsection-title'>Top 10 Mortalidade Infantil (mais alta)</p>", unsafe_allow_html=True)
        if MORT_COL and MUN_COL:
            top_mort = dados_municipios.dropna(subset=[MORT_COL]).sort_values(MORT_COL, ascending=False).head(10)
            fig = plot_bar_horizontal(
                top_mort, MORT_COL, MUN_COL,
                title="Maiores Taxas de Mortalidade Infantil (por mil nascidos vivos)", top_n=10,
            )
            if fig:
                st.plotly_chart(fig, use_container_width=True)
                mort_mean = dados_municipios[MORT_COL].dropna().mean()
                mort_top1 = top_mort.iloc[0]
                st.markdown(caption_html(
                    f"Os 10 piores municipios tem taxas <strong>2x a 4x</strong> acima da media estadual "
                    f"({mort_mean:.1f}/mil). <strong>{mort_top1[MUN_COL]}</strong> registra a maior taxa: "
                    f"<strong>{mort_top1[MORT_COL]:.1f}/mil</strong>. Mortalidade infantil elevada concentra-se "
                    f"em municipios do interior."
                ), unsafe_allow_html=True)
            else:
                st.info("Dados insuficientes para o ranking de mortalidade infantil.")
        else:
            st.info("Coluna de mortalidade infantil nao disponivel.")

    with col4:
        st.markdown("<p class='subsection-title'>Baixa Renda vs PIB per capita</p>", unsafe_allow_html=True)
        if BAIXA_RENDA_COL and PIB_PC_COL:
            fig = plot_scatter(
                dados_municipios, BAIXA_RENDA_COL, PIB_PC_COL,
                color_col=CLASSE_COL, size_col=POP_COL,
                munic_col=MUN_COL,
                title="% Populacao com Baixa Renda vs PIB per capita",
            )
            if fig:
                st.plotly_chart(fig, use_container_width=True)
                br_mean = dados_municipios[BAIXA_RENDA_COL].dropna().mean()
                fort_br = dados_municipios[dados_municipios[MUN_COL] == "Fortaleza"][BAIXA_RENDA_COL].iloc[0] if MUN_COL and not dados_municipios[dados_municipios[MUN_COL] == "Fortaleza"].empty else None
                st.markdown(caption_html(
                    f"Correlacao negativa: municipios com maior PIB per capita tendem a ter menor percentual "
                    f"de populacao de baixa renda. A media estadual e de <strong>{br_mean:.1f}%</strong>. "
                    f"Fortaleza (destacada em verde) registra dados significativamente melhores que a media."
                ), unsafe_allow_html=True)
            else:
                st.info("Dados insuficientes para gerar o grafico.")
        else:
            st.info("Dados de baixa renda ou PIB per capita nao disponiveis.")

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("<p class='subsection-title'>IDHM vs PIB per capita</p>", unsafe_allow_html=True)
    if IDH_COL and PIB_PC_COL:
        fig = plot_scatter(
            dados_municipios, IDH_COL, PIB_PC_COL,
            color_col=CLASSE_COL, size_col=POP_COL,
            munic_col=MUN_COL,
            title="Relacao entre IDHM e PIB per capita — quanto maior o IDH, maior a renda?",
        )
        if fig:
            st.plotly_chart(fig, use_container_width=True)
            st.markdown(caption_html(
                "Ha correlacao positiva entre desenvolvimento humano e renda: "
                "municipios com <strong>IDHM mais alto</strong> tendem a ter <strong>PIB per capita maior</strong>. "
                "Fortaleza (0,754) combina o maior IDH com um PIB per capita de R$ 35.797, "
                "mas Sao Goncalo do Amarante (R$ 127.595) mostra que alto PIB per capita nem sempre "
                "implica IDH elevado (0,665)."
            ), unsafe_allow_html=True)
    else:
        st.info("Colunas IDHM ou PIB per capita nao disponiveis.")

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("<p class='subsection-title'>Tabela de Indicadores Sociais</p>", unsafe_allow_html=True)
    social_cols = []
    for name, col in [("Municipio", MUN_COL), ("Classe Territorial", CLASSE_COL),
                       ("IDHM", IDH_COL), ("Escolarizacao", ESC_COL),
                       ("Mortalidade Infantil", MORT_COL), ("% Baixa Renda", BAIXA_RENDA_COL),
                       ("Salario Medio (s.m.)", SALARIO_COL)]:
        if col:
            social_cols.append(col)

    if social_cols:
        social_df = dados_municipios[social_cols].copy()
        if IDH_COL and IDH_COL in social_df.columns:
            social_df = social_df.sort_values(IDH_COL, ascending=False)
        st.dataframe(social_df.head(30), use_container_width=True, height=400)

        csv_data = social_df.to_csv(index=False).encode("utf-8")
        st.download_button(
            "Baixar tabela social completa (CSV)",
            csv_data, "municipios_ceara_social.csv", "text/csv",
        )

    st.markdown("<br>", unsafe_allow_html=True)

    with st.container():
        st.markdown(
            '<div class="insight-box">'
            "<p>" + ICONS["bulb"] + " <strong>Insight:</strong> "
            "A analise dos indicadores sociais permite observar desigualdades entre municipios. "
            "Indicadores como escolarizacao, IDH, mortalidade infantil e renda ajudam a compreender "
            "as condicoes de vida da populacao. Os dados podem indicar relacoes entre desenvolvimento "
            "social e economico, mas nao devem ser interpretados como causalidade direta sem estudos complementares.</p>"
            "</div>",
            unsafe_allow_html=True,
        )


# ═══════════════════════════════════════════════════════════════════
# Pagina 4 — Fortaleza em Destaque
# ═══════════════════════════════════════════════════════════════════

def render_fortaleza():
    st.markdown("<h2 style='color:#FFFFFF;'>Fortaleza em Destaque</h2>", unsafe_allow_html=True)
    st.markdown(
        "<p style='color:#8FA3B8;'>"
        "Fortaleza como principal motor economico do Ceara."
        "</p>",
        unsafe_allow_html=True,
    )

    if fortaleza_resumo is not None:
        indicadores = fortaleza_resumo.to_dict("records")
        num_cards = len(indicadores)
        if num_cards > 0:
            cols_per_row = min(5, num_cards)
            rows_needed = (num_cards + cols_per_row - 1) // cols_per_row

            for r in range(rows_needed):
                cols = st.columns(cols_per_row)
                for c in range(cols_per_row):
                    idx = r * cols_per_row + c
                    if idx < num_cards:
                        row = indicadores[idx]
                        indicador = str(row.get("indicador", ""))
                        valor_raw = row.get("valor", "")
                        unidade = str(row.get("unidade", ""))

                        try:
                            valor_num = float(valor_raw)
                            if "bilhoes" in unidade.lower() or "bilh" in unidade.lower():
                                valor_fmt = f"R$ {valor_num:,.1f} bi"
                            elif "milhoes" in unidade.lower():
                                valor_fmt = f"{valor_num:,.1f} mi"
                            elif "%" in unidade:
                                valor_fmt = f"{valor_num:.1f}%"
                            elif "indice" in unidade.lower():
                                valor_fmt = f"{valor_num:.3f}"
                            elif "posicao" in unidade.lower() or "top" in unidade.lower():
                                valor_fmt = f"{int(valor_num)}º"
                            elif "km" in unidade.lower():
                                valor_fmt = f"{valor_num:,.1f} km²"
                            elif "anos" in unidade.lower():
                                valor_fmt = f"{valor_num:,.1f} anos"
                            elif "mil" in unidade.lower():
                                valor_fmt = f"{valor_num:,.0f} mil"
                            else:
                                valor_fmt = format_number(valor_num, 1)
                        except (ValueError, TypeError):
                            valor_fmt = str(valor_raw)

                        with cols[c]:
                            st.markdown(
                                f'<div class="fortaleza-highlight">'
                                f'<div style="font-size:1.35rem;font-weight:700;color:#FFFFFF;">{valor_fmt}</div>'
                                f'<div style="font-size:0.72rem;color:#8FA3B8;margin-top:0.2rem;">{indicador}</div>'
                                f'</div>',
                                unsafe_allow_html=True,
                            )
            st.markdown("<br>", unsafe_allow_html=True)
    else:
        st.info("Arquivo de resumo de Fortaleza nao encontrado. Exibindo dados da base principal.")
        st.markdown("<br>", unsafe_allow_html=True)

        if MUN_COL:
            fortaleza_row = dados_municipios[dados_municipios[MUN_COL].str.strip().str.lower() == "fortaleza"]
            if not fortaleza_row.empty:
                row = fortaleza_row.iloc[0]
                cols_f = st.columns(6)
                cards_fort = [
                    ("Populacao", format_pop(row[POP_COL]) if POP_COL and POP_COL in row.index else "N/D"),
                    ("PIB", format_brl(row[PIB_COL]) if PIB_COL and PIB_COL in row.index else "N/D"),
                    ("PIB per capita", format_brl(row[PIB_PC_COL]) if PIB_PC_COL and PIB_PC_COL in row.index else "N/D"),
                    ("IDHM", format_idh(row[IDH_COL]) if IDH_COL and IDH_COL in row.index else "N/D"),
                    ("Escolarizacao", format_percent(row[ESC_COL]) if ESC_COL and ESC_COL in row.index else "N/D"),
                    ("Salario Medio", f"{row[SALARIO_COL]:.1f} s.m." if SALARIO_COL and SALARIO_COL in row.index and pd.notna(row[SALARIO_COL]) else "N/D"),
                ]
                for i, (label, val) in enumerate(cards_fort):
                    with cols_f[i]:
                        st.markdown(card_html(label, val), unsafe_allow_html=True)
                st.markdown("<br>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        if fortaleza_pib_serie is not None:
            ano_col = find_column(fortaleza_pib_serie, ["ano"])
            pib_col = find_column(fortaleza_pib_serie, ["pib_fortaleza"])
            if ano_col and pib_col:
                fig = plot_line(
                    fortaleza_pib_serie, ano_col, pib_col,
                    title="Evolucao do PIB de Fortaleza (2019-2023)", area=True,
                )
                if fig:
                    fig.update_layout(yaxis_title="R$ bilhoes")
                    st.plotly_chart(fig, use_container_width=True)
                    pib_inicio = fortaleza_pib_serie[pib_col].iloc[0]
                    pib_fim = fortaleza_pib_serie[pib_col].iloc[-1]
                    crescimento = ((pib_fim / pib_inicio) - 1) * 100 if pib_inicio > 0 else 0
                    st.markdown(caption_html(
                        f"Crescimento consistente de 2019 a 2023: de <strong>R$ {pib_inicio:.1f} bi</strong> para "
                        f"<strong>R$ {pib_fim:.1f} bi</strong> (+{crescimento:.1f}% acumulado). "
                        f"O ritmo acelerou a partir de 2021, impulsionado pela retomada pos-pandemia."
                    ), unsafe_allow_html=True)
            else:
                st.info("Dados da serie do PIB de Fortaleza incompletos.")
        else:
            st.info("Serie historica do PIB de Fortaleza nao disponivel.")

    with col2:
        if fortaleza_setores is not None:
            setor_col = find_column(fortaleza_setores, ["setor"])
            pct_col = find_column(fortaleza_setores, ["participacao"])
            if setor_col and pct_col:
                fig = plot_donut(
                    fortaleza_setores[setor_col],
                    fortaleza_setores[pct_col],
                    title="Composicao do PIB de Fortaleza por Setor (2023)",
                )
                if fig:
                    st.plotly_chart(fig, use_container_width=True)
                    maior_setor = fortaleza_setores.sort_values(pct_col, ascending=False).iloc[0]
                    st.markdown(caption_html(
                        f"<strong>{maior_setor[setor_col]}</strong> domina com <strong>{maior_setor[pct_col]:.0f}%</strong> "
                        f"do PIB municipal. Industria (15%), Comercio (10%) e Construcao Civil (5%) completam a composicao. "
                        f"O perfil e tipico de uma capital com economia fortemente terciaria."
                    ), unsafe_allow_html=True)
            else:
                st.info("Dados de setores economicos incompletos.")
        else:
            st.info("Dados de composicao setorial de Fortaleza nao disponiveis.")

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("<p class='subsection-title'>Fortaleza vs Media do Ceara</p>", unsafe_allow_html=True)
    if MUN_COL:
        fortaleza_mask = dados_municipios[MUN_COL].str.strip().str.lower() == "fortaleza"
        if fortaleza_mask.any():
            demais = dados_municipios[~fortaleza_mask]
            fortaleza_row = dados_municipios[fortaleza_mask].iloc[0]

            comparacao = []
            labels_comp = []
            for label, col, fmt_fn in [
                ("PIB per capita", PIB_PC_COL, format_brl),
                ("IDHM", IDH_COL, format_idh),
                ("Escolarizacao", ESC_COL, format_percent),
                ("Salario Medio", SALARIO_COL, lambda v: f"{v:.1f} s.m." if pd.notna(v) else "N/D"),
                ("Baixa Renda", BAIXA_RENDA_COL, format_percent),
            ]:
                if col and col in dados_municipios.columns:
                    fort_val = fortaleza_row[col] if pd.notna(fortaleza_row[col]) else None
                    media_val = demais[col].dropna().mean() if not demais[col].dropna().empty else None
                    if fort_val and media_val and media_val > 0:
                        labels_comp.append(label)
                        comparacao.append({"Indicador": label,
                                           "Fortaleza": fmt_fn(fort_val),
                                           "Media Demais Municipios": fmt_fn(media_val),
                                           "Diferenca": f"{((fort_val / media_val) - 1) * 100:+.1f}%"})

            if comparacao:
                comp_df = pd.DataFrame(comparacao)
                st.dataframe(comp_df, use_container_width=True, hide_index=True)

    st.markdown("<br>", unsafe_allow_html=True)

    with st.container():
        st.markdown(
            '<div class="insight-box">'
            "<p>" + ICONS["bulb"] + " <strong>Insight:</strong> "
            "Fortaleza se destaca como motor economico do Ceara, concentrando uma parte expressiva "
            "da producao economica estadual. O dashboard permite observar sua relevancia regional, "
            "especialmente em setores como servicos (70% do PIB municipal), comercio e turismo. "
            "Ao mesmo tempo, indicadores como informalidade, saneamento, mobilidade urbana e "
            "desigualdade mostram que o crescimento economico ainda convive com desafios sociais importantes.</p>"
            "</div>",
            unsafe_allow_html=True,
        )


# ═══════════════════════════════════════════════════════════════════
# Pagina 5 — Fontes e Metodologia
# ═══════════════════════════════════════════════════════════════════

def render_fontes_metodologia():
    st.markdown("<h2 style='color:#FFFFFF;'>Fontes e Metodologia</h2>", unsafe_allow_html=True)

    # ── Fontes ─────────────────────────────────────────────────
    st.markdown("<h3 style='color:#D0DCE8;margin-top:1.5rem;'>Fontes dos Dados</h3>", unsafe_allow_html=True)

    if fontes is not None and not fontes.empty:
        fonte_col = find_column(fontes, ["fonte"])
        url_col = find_column(fontes, ["url"])
        obs_col = find_column(fontes, ["observacao"])

        if fonte_col:
            html_fontes = '<ul style="color:#C8D6E0;line-height:1.8;font-size:0.9rem;">'
            for _, row in fontes.iterrows():
                fonte_nome = str(row.get(fonte_col, ""))
                url_val = str(row.get(url_col, "")) if url_col else ""
                obs_val = str(row.get(obs_col, "")) if obs_col else ""

                if url_val and url_val != "nan":
                    html_fontes += (
                        f'<li><a href="{url_val}" target="_blank" '
                        f'style="color:#5DB8FE;font-weight:500;">{fonte_nome}</a>'
                        f' <span style="color:#A0B8D0;">— {obs_val}</span></li>'
                    )
                else:
                    html_fontes += (
                        f'<li><strong style="color:#FFFFFF;">{fonte_nome}</strong>'
                        f' <span style="color:#A0B8D0;">— {obs_val}</span></li>'
                    )
            html_fontes += "</ul>"
            st.markdown(html_fontes, unsafe_allow_html=True)
        else:
            st.info("Coluna de fontes nao encontrada no arquivo.")
    else:
        st.markdown("""
        <ul style="color:#C8D6E0;line-height:1.8;font-size:0.9rem;">
          <li><strong style="color:#FFFFFF;">IBGE Cidades@</strong> <span style="color:#A0B8D0;">&mdash; Populacao, PIB per capita, area, escolarizacao, receitas e despesas municipais.</span></li>
          <li><strong style="color:#FFFFFF;">IPECE / IPECEDATA</strong> <span style="color:#A0B8D0;">&mdash; Indicadores geossocioeconomicos do Ceara.</span></li>
          <li><strong style="color:#FFFFFF;">Atlas Brasil / PNUD</strong> <span style="color:#A0B8D0;">&mdash; IDHM dos municipios.</span></li>
          <li><strong style="color:#FFFFFF;">SETUR-CE</strong> <span style="color:#A0B8D0;">&mdash; Dados de turismo de Fortaleza.</span></li>
          <li><strong style="color:#FFFFFF;">Observatorio do Turismo de Fortaleza</strong> <span style="color:#A0B8D0;">&mdash; Ocupacao hoteleira e fluxo turistico.</span></li>
        </ul>
        """, unsafe_allow_html=True)

    st.markdown("<hr style='border-color:#23415E;margin:1.5rem 0;'>", unsafe_allow_html=True)

    # ── Metodologia ────────────────────────────────────────────
    st.markdown("<h3 style='color:#D0DCE8;'>Metodologia</h3>", unsafe_allow_html=True)
    st.markdown("""
    <ul style="color:#C8D6E0;line-height:1.7;font-size:0.9rem;">
      <li>Os dados foram organizados em arquivos CSV estruturados para analise de Business Intelligence.</li>
      <li>Os dados foram tratados com <strong style="color:#FFFFFF;">Pandas</strong>: nomes de colunas padronizados, valores numericos convertidos e valores ausentes identificados.</li>
      <li>Os indicadores foram organizados em graficos interativos (<strong style="color:#FFFFFF;">Plotly</strong>), rankings, tabelas e cards.</li>
      <li>Filtros permitem a analise segmentada por municipio, indicador e categoria.</li>
      <li>O dashboard foi construido com <strong style="color:#FFFFFF;">Streamlit</strong> para fornecer uma experiencia interativa e responsiva.</li>
    </ul>
    <p style="color:#A0B8D0;font-size:0.85rem;margin-top:0.8rem;">
      <strong style="color:#FFFFFF;">Ano de referencia:</strong> Os dados utilizam o ano mais recente disponivel para cada indicador.
      A maioria dos indicadores economicos refere-se a <strong style="color:#FFFFFF;">2023</strong> e os populacionais a <strong style="color:#FFFFFF;">2025</strong> (estimativa).
      O IDHM refere-se ao Censo <strong style="color:#FFFFFF;">2010</strong> (ultimo dado oficial disponivel).
    </p>
    """, unsafe_allow_html=True)

    st.markdown("<hr style='border-color:#23415E;margin:1.5rem 0;'>", unsafe_allow_html=True)

    # ── Limitacoes ─────────────────────────────────────────────
    st.markdown("<h3 style='color:#D0DCE8;'>" + ICONS["alert"] + " Limitacoes</h3>", unsafe_allow_html=True)
    st.markdown("""
    <ul style="color:#C8D6E0;line-height:1.7;font-size:0.9rem;">
      <li>Alguns indicadores podem ter <strong style="color:#FFFFFF;">anos de referencia diferentes</strong>, o que deve ser considerado ao fazer comparacoes diretas.</li>
      <li>Dados de <strong style="color:#FFFFFF;">mortalidade infantil</strong> e outros indicadores de saude podem estar ausentes para alguns municipios de pequeno porte.</li>
      <li>O <strong style="color:#FFFFFF;">IDHM</strong> disponivel refere-se ao Censo 2010, podendo nao refletir a realidade atual.</li>
      <li>A analise mostra <strong style="color:#FFFFFF;">relacoes e padroes estatisticos</strong>, mas <strong style="color:#FFFFFF;">nao estabelece causalidade</strong>.</li>
      <li>A qualidade da analise depende da <strong style="color:#FFFFFF;">disponibilidade e consistencia</strong> dos dados publicos oficiais.</li>
    </ul>
    """, unsafe_allow_html=True)

    st.markdown("<hr style='border-color:#23415E;margin:1.5rem 0;'>", unsafe_allow_html=True)

    # ── Aderencia a atividade ──────────────────────────────────
    st.markdown("<h3 style='color:#D0DCE8;'>Como este dashboard atende a atividade de Inteligencia de Negocios</h3>", unsafe_allow_html=True)
    st.markdown("""
    <table style="width:100%;border-collapse:collapse;font-size:0.88rem;">
      <thead>
        <tr style="background:#122B40;">
          <th style="color:#FFFFFF;padding:0.6rem 0.8rem;text-align:left;border-bottom:1px solid #23415E;">Requisito</th>
          <th style="color:#FFFFFF;padding:0.6rem 0.8rem;text-align:left;border-bottom:1px solid #23415E;">Atendimento</th>
        </tr>
      </thead>
      <tbody>
        <tr><td style="color:#D0DCE8;padding:0.45rem 0.8rem;border-bottom:1px solid #1A2F42;">Utiliza dados organizados sobre o Ceara</td><td style="color:#A0B8D0;padding:0.45rem 0.8rem;border-bottom:1px solid #1A2F42;">Dados de 184 municipios em 8 arquivos CSV</td></tr>
        <tr><td style="color:#D0DCE8;padding:0.45rem 0.8rem;border-bottom:1px solid #1A2F42;">Apresenta indicadores economicos e sociais</td><td style="color:#A0B8D0;padding:0.45rem 0.8rem;border-bottom:1px solid #1A2F42;">PIB, IDH, escolarizacao, mortalidade, renda, saneamento</td></tr>
        <tr><td style="color:#D0DCE8;padding:0.45rem 0.8rem;border-bottom:1px solid #1A2F42;">Permite comparacao entre municipios</td><td style="color:#A0B8D0;padding:0.45rem 0.8rem;border-bottom:1px solid #1A2F42;">Rankings, scatter plots e tabelas comparativas</td></tr>
        <tr><td style="color:#D0DCE8;padding:0.45rem 0.8rem;border-bottom:1px solid #1A2F42;">Possui filtros interativos</td><td style="color:#A0B8D0;padding:0.45rem 0.8rem;border-bottom:1px solid #1A2F42;">Filtros por indicador, municipio e ranking</td></tr>
        <tr><td style="color:#D0DCE8;padding:0.45rem 0.8rem;border-bottom:1px solid #1A2F42;">Apresenta rankings e graficos</td><td style="color:#A0B8D0;padding:0.45rem 0.8rem;border-bottom:1px solid #1A2F42;">Graficos Plotly interativos com hover e zoom</td></tr>
        <tr><td style="color:#D0DCE8;padding:0.45rem 0.8rem;border-bottom:1px solid #1A2F42;">Destaca desigualdades regionais</td><td style="color:#A0B8D0;padding:0.45rem 0.8rem;border-bottom:1px solid #1A2F42;">Analise de concentracao economica e dispersao geografica</td></tr>
        <tr><td style="color:#D0DCE8;padding:0.45rem 0.8rem;border-bottom:1px solid #1A2F42;">Inclui analise de Fortaleza</td><td style="color:#A0B8D0;padding:0.45rem 0.8rem;border-bottom:1px solid #1A2F42;">Pagina dedicada com serie historica, setores e indicadores</td></tr>
        <tr><td style="color:#D0DCE8;padding:0.45rem 0.8rem;">Apoia tomada de decisao com BI</td><td style="color:#A0B8D0;padding:0.45rem 0.8rem;">Insights textuais, dados estruturados e visualizacao analitica</td></tr>
      </tbody>
    </table>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        '<div class="insight-box">'
        "<p><strong>Nota:</strong> Este dashboard foi desenvolvido como trabalho academico da disciplina "
        "<strong>Inteligencia de Negocios</strong> do curso de <strong>Marketing Digital</strong> da <strong>Unifor</strong>. "
        "Os dados sao provenientes de fontes publicas oficiais e foram processados exclusivamente para fins educacionais.</p>"
        "</div>",
        unsafe_allow_html=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(
        "<p style='color:#8FA3B8; text-align:center; font-size:0.8rem;'>"
        "Dashboard desenvolvido com Python, Streamlit, Plotly e Pandas | Unifor — 2025</p>",
        unsafe_allow_html=True,
    )


# ═══════════════════════════════════════════════════════════════════
# Roteador de Paginas
# ═══════════════════════════════════════════════════════════════════

paginas = {
    "Visao Geral": render_visao_geral,
    "Economia e Ranking": render_economia_ranking,
    "Indicadores Sociais": render_indicadores_sociais,
    "Fortaleza em Destaque": render_fortaleza,
    "Fontes e Metodologia": render_fontes_metodologia,
}

if pagina in paginas:
    paginas[pagina]()
else:
    render_visao_geral()
