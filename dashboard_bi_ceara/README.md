# Dashboard Socioeconomico do Ceara

Dashboard interativo de Business Intelligence para analise dos indicadores socioeconomicos dos municipios cearenses.

## Contexto Academico

Trabalho da disciplina **Inteligencia de Negocios**, curso de **Marketing Digital** da **Unifor**.

**Tema:** Analise Socioeconomica do Estado do Ceara.

## Objetivo

Permitir a analise visual e interativa de indicadores como PIB, PIB per capita, IDHM, populacao, escolarizacao, mortalidade infantil, saneamento e desigualdades regionais, apoiando a tomada de decisao com tecnicas de Business Intelligence.

## Tecnologias

- **Python 3.10+**
- **Streamlit** — framework para dashboards interativos
- **Plotly Express / Graph Objects** — graficos interativos
- **Pandas** — manipulacao e analise de dados
- **NumPy** — operacoes numericas
- **streamlit-option-menu** — navegacao lateral com icones

## Estrutura de Pastas

```text
dashboard_bi_ceara/
├── app.py                  # Aplicacao principal Streamlit
├── requirements.txt        # Dependencias Python
├── README.md               # Este arquivo
├── AGENT.md                # Guia para agentes/desenvolvedores
├── data/                   # Arquivos CSV com os dados
│   ├── dados_municipios.csv
│   ├── indicadores_long.csv
│   ├── rankings.csv
│   ├── fortaleza_resumo.csv
│   ├── fortaleza_pib_serie.csv
│   ├── fortaleza_setores.csv
│   ├── fontes.csv
│   └── modelo_bi.csv
├── src/
│   ├── __init__.py
│   ├── data_loader.py      # Carregamento dos CSVs
│   ├── data_cleaning.py    # Limpeza e padronizacao
│   ├── metrics.py          # KPIs e insights textuais
│   ├── charts.py           # Funcoes de graficos Plotly
│   └── utils.py            # Formatadores, CSS, cards HTML
└── assets/
    └── .gitkeep
```

## Como Instalar e Executar

```bash
cd dashboard_bi_ceara
pip install -r requirements.txt
streamlit run app.py
```

O dashboard sera aberto automaticamente no navegador em `http://localhost:8501`.

## Paginas do Dashboard

| Pagina | Descricao |
|---|---|
| Visao Geral | Panorama com KPIs, histogramas e dispersao PIB vs Populacao |
| Economia e Ranking | Rankings customizaveis, dispersao com eixos selecionaveis, tabela economica |
| Indicadores Sociais | Rankings de IDHM, escolarizacao, mortalidade, correlacoes sociais |
| Fortaleza em Destaque | Cards de indicadores, serie temporal do PIB, composicao setorial, comparacao com media |
| Fontes e Metodologia | Fontes oficiais, metodologia, limitacoes e aderencia a atividade |

## Fontes dos Dados

- IBGE Cidades@
- IPECE / IPECEDATA
- Atlas Brasil / PNUD (IDHM)
- SETUR-CE
- Observatorio do Turismo de Fortaleza

## Limitacoes

- Alguns indicadores possuem anos de referencia diferentes.
- O IDHM refere-se ao Censo 2010 (ultimo dado oficial disponivel).
- Dados de mortalidade infantil estao ausentes para municipios de pequeno porte.
- A analise mostra padroes e correlacoes, nao causalidade.
