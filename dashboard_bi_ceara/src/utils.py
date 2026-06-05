def format_brl(value):
    if value is None:
        return "Nao disponivel"
    try:
        v = float(value)
        if v >= 1_000_000_000:
            return f"R$ {v/1_000_000_000:,.2f} bi"
        elif v >= 1_000_000:
            return f"R$ {v/1_000_000:,.2f} mi"
        else:
            return f"R$ {v:,.2f}"
    except (ValueError, TypeError):
        return "Nao disponivel"


def format_number(value, decimals=0):
    if value is None:
        return "Nao disponivel"
    try:
        v = float(value)
        if v >= 1_000_000:
            return f"{v/1_000_000:,.{decimals}f} mi"
        elif v >= 1_000:
            return f"{v/1_000:,.{decimals}f} mil"
        else:
            return f"{v:,.{decimals}f}"
    except (ValueError, TypeError):
        return "Nao disponivel"


def format_pop(value):
    if value is None:
        return "Nao disponivel"
    try:
        v = float(value)
        if v >= 1_000_000:
            return f"{v/1_000_000:,.1f} milhoes"
        elif v >= 1_000:
            return f"{v/1_000:,.0f} mil"
        else:
            return f"{v:,.0f}"
    except (ValueError, TypeError):
        return "Nao disponivel"


def format_percent(value, decimals=1):
    if value is None:
        return "Nao disponivel"
    try:
        return f"{float(value):.{decimals}f}%"
    except (ValueError, TypeError):
        return "Nao disponivel"


def format_idh(value):
    if value is None:
        return "Nao disponivel"
    try:
        return f"{float(value):.3f}"
    except (ValueError, TypeError):
        return "Nao disponivel"


def safe_get(df, col, default=None):
    if col in df.columns:
        return df[col]
    return default


def has_column(df, col):
    return col in df.columns


ICONS = {
    "building": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#2196F3" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="2" width="16" height="20" rx="2"/><line x1="9" y1="6" x2="9" y2="6.01"/><line x1="15" y1="6" x2="15" y2="6.01"/><line x1="9" y1="10" x2="9" y2="10.01"/><line x1="15" y1="10" x2="15" y2="10.01"/><line x1="9" y1="14" x2="9" y2="14.01"/><line x1="15" y1="14" x2="15" y2="14.01"/><path d="M9 18h6v4H9z"/></svg>',
    "users": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#4CAF50" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>',
    "dollar": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#F39C12" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="1" x2="12" y2="23"/><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/></svg>',
    "trending": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#2196F3" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 6 13.5 15.5 8.5 10.5 1 18"/><polyline points="17 6 23 6 23 12"/></svg>',
    "award": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#9B59B6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="7"/><polyline points="8.21 13.89 7 23 12 20 17 23 15.79 13.88"/></svg>',
    "book": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#1ABC9C" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>',
    "heart": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#E74C3C" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/></svg>',
    "download": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:middle;"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>',
    "bulb": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#F39C12" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:middle;margin-right:4px;"><path d="M9 18h6"/><path d="M10 22h4"/><path d="M15.09 14c.18-.98.65-1.74 1.41-2.5A4.65 4.65 0 0 0 18 8 6 6 0 0 0 6 8c0 1 .23 2.23 1.5 3.5A4.61 4.61 0 0 1 8.91 14"/></svg>',
    "chart": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#2196F3" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:middle;margin-right:6px;"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/></svg>',
    "alert": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#F39C12" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:middle;margin-right:4px;"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>',
}


def card_html(titulo, valor, icone=""):
    icon_content = icone if icone and "<svg" in icone else f'<span style="font-size:1.5rem;">{icone}</span>' if icone else ""
    return f"""
    <div class="metric-card">
        <div class="metric-card-icon">{icon_content}</div>
        <div class="metric-card-value">{valor}</div>
        <div class="metric-card-label">{titulo}</div>
    </div>
    """


def caption_html(texto):
    return f"""
    <div class="chart-caption">
        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#5DB8FE" stroke-width="2"
             stroke-linecap="round" stroke-linejoin="round" style="vertical-align:middle;margin-right:5px;flex-shrink:0;">
            <circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/>
            <line x1="12" y1="8" x2="12.01" y2="8"/>
        </svg>
        <span>{texto}</span>
    </div>
    """


CUSTOM_CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .main .block-container {
        padding-top: 1rem;
        padding-bottom: 1rem;
        max-width: 95rem;
    }

    header[data-testid="stHeader"] {
        background-color: #071827;
    }

    /* ── Sidebar ────────────────────────────── */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0A1628 0%, #0E1F36 100%);
        border-right: 1px solid #23415E;
        box-shadow: inset -1px 0 0 rgba(255,255,255,0.02);
    }
    section[data-testid="stSidebar"] .stRadio label {
        color: #C8D6E0 !important;
        font-size: 0.9rem;
        padding: 0.5rem 0.75rem;
        border-radius: 8px;
        transition: all 0.2s;
    }
    section[data-testid="stSidebar"] .stRadio label:hover {
        background: rgba(33, 150, 243, 0.12);
        color: #FFFFFF !important;
    }
    section[data-testid="stSidebar"] .stRadio [data-testid="stMarkdownContainer"] p {
        color: #7A95B0;
        font-size: 0.75rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    section[data-testid="stSidebar"] .stMarkdown p {
        color: #B0C4D5;
    }
    section[data-testid="stSidebar"] .stMarkdown h2 {
        color: #FFFFFF !important;
    }
    section[data-testid="stSidebar"] hr {
        border-color: #23415E;
        margin: 1rem 0;
        opacity: 0.7;
    }

    .stApp {
        background-color: #071827;
    }

    /* ── Global text ────────────────────────── */
    .main .stMarkdown p, .main [data-testid="stMarkdownContainer"] p {
        color: #E0E8F0 !important;
    }
    .main .stMarkdown li, .main [data-testid="stMarkdownContainer"] li {
        color: #C8D6E0 !important;
    }
    .main .stMarkdown strong, .main [data-testid="stMarkdownContainer"] strong {
        color: #FFFFFF !important;
    }
    .main .stMarkdown a, .main [data-testid="stMarkdownContainer"] a {
        color: #5DB8FE !important;
    }
    .main .stMarkdown a:hover, .main [data-testid="stMarkdownContainer"] a:hover {
        color: #8AD0FF !important;
    }
    .main .stMarkdown table, .main [data-testid="stMarkdownContainer"] table {
        color: #D0DCE8 !important;
    }
    .main .stMarkdown table td, .main [data-testid="stMarkdownContainer"] table td {
        color: #C8D6E0 !important;
    }
    .main .stMarkdown table th, .main [data-testid="stMarkdownContainer"] table th {
        color: #FFFFFF !important;
    }
    .main .stMarkdown hr, .main [data-testid="stMarkdownContainer"] hr {
        border-color: #23415E !important;
    }
    .main .stMarkdown h3, .main [data-testid="stMarkdownContainer"] h3 {
        color: #FFFFFF !important;
    }

    /* ── KPI Cards ──────────────────────────── */
    .metric-card {
        background: linear-gradient(135deg, #0B2236 0%, #102C44 100%);
        border: 1px solid #1A2F42;
        border-radius: 10px;
        padding: 1rem 0.6rem;
        text-align: center;
        transition: transform 0.15s, box-shadow 0.15s, border-color 0.15s;
        height: 100%;
    }
    .metric-card:hover {
        transform: translateY(-1px);
        box-shadow: 0 4px 16px rgba(33, 150, 243, 0.12);
        border-color: #2196F3;
    }
    .metric-card-icon {
        margin-bottom: 0.25rem;
        display: flex;
        justify-content: center;
    }
    .metric-card-value {
        font-size: 1.15rem;
        font-weight: 700;
        color: #FFFFFF;
        line-height: 1.2;
        margin: 0.2rem 0;
    }
    .metric-card-label {
        font-size: 0.7rem;
        color: #6A8CA0;
        margin-top: 0.15rem;
        font-weight: 400;
        text-transform: uppercase;
        letter-spacing: 0.03em;
    }

    /* ── Insight Box ────────────────────────── */
    .insight-box {
        background: linear-gradient(135deg, #0B2236 0%, #0F2A42 100%);
        border-left: 3px solid #2196F3;
        border-radius: 6px;
        padding: 1rem 1.25rem;
        margin: 0.5rem 0;
    }
    .insight-box p {
        color: #C8D3DD;
        font-size: 0.88rem;
        line-height: 1.55;
        margin: 0;
    }
    .insight-box strong {
        color: #FFFFFF;
    }

    /* ── Section Titles ─────────────────────── */
    .page-title {
        font-size: 1.4rem;
        font-weight: 600;
        color: #FFFFFF;
        margin-bottom: 0.3rem;
        padding-bottom: 0;
    }
    .page-subtitle {
        font-size: 0.85rem;
        color: #A0B8D0;
        margin-bottom: 1.5rem;
    }
    .section-title {
        font-size: 1.15rem;
        font-weight: 600;
        color: #FFFFFF;
        margin-bottom: 0.5rem;
        padding-bottom: 0.4rem;
        border-bottom: 1px solid #1A2F42;
    }
    .subsection-title {
        font-size: 0.92rem;
        font-weight: 600;
        color: #D0DCE8 !important;
        margin-top: 1rem;
        margin-bottom: 0.4rem;
    }

    /* ── Fortaleza Cards ───────────────────── */
    .fortaleza-highlight {
        background: linear-gradient(135deg, #0F2A42 0%, #163A55 100%);
        border: 1px solid #4CAF50;
        border-radius: 10px;
        padding: 1rem 0.8rem;
        text-align: center;
        color: #D0DCE8;
    }
    .fortaleza-highlight div {
        color: #D0DCE8;
    }

    /* ── Tables ─────────────────────────────── */
    .stDataFrame {
        border-radius: 8px;
        overflow: hidden;
    }
    div[data-testid="stMetricValue"] {
        color: #FFFFFF !important;
        font-weight: 700 !important;
    }
    div[data-testid="stMetricLabel"] {
        color: #8FA3B8 !important;
    }

    .stButton button {
        background: #1A3A55;
        color: #C8D3DD;
        border: 1px solid #2A4A65;
        border-radius: 8px;
        padding: 0.4rem 1.2rem;
        font-weight: 500;
        font-size: 0.85rem;
        transition: all 0.2s;
    }
    .stButton button:hover {
        background: #2196F3;
        color: #FFFFFF;
        border-color: #2196F3;
    }

    /* ── DataFrame / Tables ────────────────── */
    .dataframe-container table {
        background-color: #0B2236 !important;
        color: #E0E0E0 !important;
        border-collapse: collapse;
        font-size: 0.82rem;
    }
    .dataframe-container th {
        background-color: #122B40 !important;
        color: #FFFFFF !important;
        font-weight: 600 !important;
        font-size: 0.78rem;
        padding: 0.5rem 0.75rem !important;
    }
    .dataframe-container td {
        background-color: #0B2236 !important;
        color: #B0C4D5 !important;
        padding: 0.4rem 0.75rem !important;
    }

    /* ── Utility ────────────────────────────── */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    .stSelectbox div[data-baseweb="select"] > div {
        background-color: #0B2236 !important;
        border-color: #1A2F42 !important;
        border-radius: 8px !important;
        font-size: 0.85rem !important;
    }
    .stSelectbox label, .stTextInput label {
        color: #B0C4D5 !important;
        font-size: 0.8rem !important;
        font-weight: 500 !important;
    }
    .stTextInput input {
        background-color: #0B2236 !important;
        border-color: #1A2F42 !important;
        border-radius: 8px !important;
        color: #FFFFFF !important;
    }

    /* ── Tabs ────────────────────────────────── */
    .stTabs [data-baseweb="tab-list"] {
        gap: 0.25rem;
        border-bottom: 1px solid #1A2F42;
    }
    .stTabs [data-baseweb="tab"] {
        color: #A0B8D0;
        font-size: 0.85rem;
        padding: 0.5rem 1rem;
        border-radius: 6px 6px 0 0;
    }
    .stTabs [aria-selected="true"] {
        color: #FFFFFF !important;
        background: #0B2236 !important;
    }

    /* ── Option Menu overrides ─────────────── */
    div[data-testid="stSidebar"] .nav-link {
        color: #1A3A5C !important;
        font-size: 0.88rem !important;
        padding: 0.6rem 0.9rem !important;
        margin: 2px 0 !important;
        border-radius: 8px !important;
        transition: all 0.15s;
        font-weight: 500 !important;
    }
    div[data-testid="stSidebar"] .nav-link:hover {
        background: rgba(33, 150, 243, 0.15) !important;
        color: #0D2B4A !important;
    }
    div[data-testid="stSidebar"] .nav-link-selected {
        background: #2196F3 !important;
        color: #FFFFFF !important;
        font-weight: 600 !important;
    }
    div[data-testid="stSidebar"] .nav-link i {
        color: #2A6090 !important;
    }
    div[data-testid="stSidebar"] .nav-link-selected i {
        color: #FFFFFF !important;
    }

    /* ── Chart Caption ──────────────────────── */
    .chart-caption {
        display: flex;
        align-items: flex-start;
        gap: 0.3rem;
        background: rgba(10, 26, 46, 0.6);
        border-left: 2px solid #3A6A8A;
        border-radius: 4px;
        padding: 0.45rem 0.75rem;
        margin-top: 0.3rem;
        margin-bottom: 0.5rem;
        font-size: 0.78rem;
        color: #A0B8D0;
        line-height: 1.45;
    }
    .chart-caption span {
        color: #A0B8D0;
    }
    .chart-caption strong {
        color: #D0DCE8;
        font-weight: 600;
    }
</style>
"""
