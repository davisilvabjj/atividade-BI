import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from .data_cleaning import find_column

COLORS = {
    "blue": "#2196F3",
    "green": "#4CAF50",
    "orange": "#F39C12",
    "red": "#E74C3C",
    "purple": "#9B59B6",
    "teal": "#1ABC9C",
    "dark_bg": "#071827",
    "card_bg": "#0B2236",
}

PLOTLY_TEMPLATE = {
    "plot_bgcolor": "rgba(7,24,39,0)",
    "paper_bgcolor": "rgba(7,24,39,0)",
    "font": {"color": "#C8D3DD"},
    "xaxis": {
        "gridcolor": "rgba(255,255,255,0.08)",
        "zerolinecolor": "rgba(255,255,255,0.1)",
        "title_font": {"color": "#8FA3B8"},
        "tickfont": {"color": "#8FA3B8"},
    },
    "yaxis": {
        "gridcolor": "rgba(255,255,255,0.08)",
        "zerolinecolor": "rgba(255,255,255,0.1)",
        "title_font": {"color": "#8FA3B8"},
        "tickfont": {"color": "#8FA3B8"},
    },
    "margin": {"l": 10, "r": 10, "t": 50, "b": 10},
}


def apply_layout(fig, title="", height=420):
    fig.update_layout(
        **PLOTLY_TEMPLATE,
        title={"text": f"<b>{title}</b>" if title else None, "x": 0, "xanchor": "left",
                "font": {"color": "#FFFFFF", "size": 16}},
        height=height,
        hoverlabel={"bgcolor": "#0B2236", "font_size": 13, "font_color": "#FFFFFF"},
        legend={"font": {"color": "#8FA3B8"}},
    )
    return fig


def plot_bar_horizontal(df, x_col, y_col, title="", top_n=10, highlight_col=None, highlight_value=None):
    if df is None or df.empty or x_col not in df.columns or y_col not in df.columns:
        return None

    plot_df = df.dropna(subset=[x_col, y_col]).sort_values(x_col, ascending=True).tail(top_n).copy()

    colors = [COLORS["blue"]] * len(plot_df)
    if highlight_col and highlight_value:
        for i, val in enumerate(plot_df[highlight_col].values):
            if str(val).strip().lower() == highlight_value.lower():
                colors[i] = COLORS["green"]

    fig = go.Figure()
    fig.add_trace(go.Bar(
        y=plot_df[y_col],
        x=plot_df[x_col],
        orientation="h",
        marker_color=colors,
        text=plot_df[x_col].apply(lambda v: f"{v:,.1f}" if abs(v) < 100 else f"{v:,.0f}"),
        textposition="outside",
        textfont={"color": "#C8D3DD"},
        hovertemplate=f"<b>%{{y}}</b><br>{title}: %{{x:,.2f}}<extra></extra>",
    ))

    apply_layout(fig, title, height=400)
    fig.update_layout(xaxis_title=None, yaxis_title=None)
    return fig


def plot_bar_horizontal_ranking(records, label_col, value_col, title="", highlight="Fortaleza"):
    if not records:
        return None

    plot_df = pd.DataFrame(records)
    plot_df = plot_df.sort_values(value_col, ascending=True)

    colors = [COLORS["blue"]] * len(plot_df)
    for i, val in enumerate(plot_df[label_col].values):
        if str(val).strip().lower() == highlight.lower():
            colors[i] = COLORS["green"]

    fig = go.Figure()
    fig.add_trace(go.Bar(
        y=plot_df[label_col],
        x=plot_df[value_col],
        orientation="h",
        marker_color=colors,
        text=plot_df[value_col].apply(lambda v: f"{v:,.2f}"),
        textposition="outside",
        textfont={"color": "#C8D3DD"},
        hovertemplate=f"<b>%{{y}}</b><br>{title}: %{{x:,.2f}}<extra></extra>",
    ))

    apply_layout(fig, title, height=400)
    fig.update_layout(xaxis_title=None, yaxis_title=None)
    return fig


def plot_scatter(df, x_col, y_col, size_col=None, color_col=None, title="", munic_col=None):
    if df is None or df.empty:
        return None
    if x_col not in df.columns or y_col not in df.columns:
        return None

    plot_df = df.dropna(subset=[x_col, y_col]).copy()

    hover_data = {}
    if munic_col and munic_col in plot_df.columns:
        hover_data[munic_col] = True
    if size_col and size_col in plot_df.columns:
        hover_data[size_col] = True

    color_discrete = None
    if color_col and color_col in plot_df.columns:
        color_discrete = {v: COLORS["blue"] if v != "Capital" else COLORS["green"]
                         for v in plot_df[color_col].unique()}
        color_discrete["Capital"] = COLORS["green"]
        color_discrete["Demais municípios"] = COLORS["blue"]

    fig = px.scatter(
        plot_df,
        x=x_col,
        y=y_col,
        size=size_col if size_col and size_col in plot_df.columns else None,
        color=color_col if color_col and color_col in plot_df.columns else None,
        color_discrete_map=color_discrete,
        hover_name=munic_col if munic_col and munic_col in plot_df.columns else None,
        hover_data=hover_data if hover_data else None,
        opacity=0.75,
        size_max=40,
    )

    apply_layout(fig, title, height=480)
    fig.update_traces(marker={"line": {"width": 0.5, "color": "rgba(255,255,255,0.3)"}})
    return fig


def plot_line(df, x_col, y_col, title="", area=False):
    if df is None or df.empty or x_col not in df.columns or y_col not in df.columns:
        return None

    plot_df = df.dropna(subset=[x_col, y_col]).sort_values(x_col)

    fig = go.Figure()
    if area:
        fig.add_trace(go.Scatter(
            x=plot_df[x_col], y=plot_df[y_col],
            mode="lines",
            fill="tozeroy",
            fillcolor="rgba(33,150,243,0.2)",
            line={"color": COLORS["blue"], "width": 3},
            name="PIB",
            hovertemplate=f"<b>{x_col}</b>: %{{x}}<br><b>{y_col}</b>: %{{y:,.2f}}<extra></extra>",
        ))
    else:
        fig.add_trace(go.Scatter(
            x=plot_df[x_col], y=plot_df[y_col],
            mode="lines+markers",
            line={"color": COLORS["blue"], "width": 3},
            marker={"size": 8, "color": COLORS["green"]},
            name="PIB",
            hovertemplate=f"<b>{x_col}</b>: %{{x}}<br><b>{y_col}</b>: %{{y:,.2f}}<extra></extra>",
        ))

    apply_layout(fig, title, height=400)
    return fig


def plot_donut(labels, values, title="", hole=0.55):
    if labels is None or values is None or len(labels) == 0:
        return None

    colors_list = [COLORS["blue"], COLORS["teal"], COLORS["orange"], COLORS["purple"],
                   COLORS["green"], COLORS["red"]]

    fig = go.Figure()
    fig.add_trace(go.Pie(
        labels=labels,
        values=values,
        hole=hole,
        marker={"colors": colors_list[:len(labels)],
                "line": {"color": COLORS["dark_bg"], "width": 2}},
        textinfo="label+percent",
        textfont={"color": "#FFFFFF", "size": 13},
        hovertemplate="<b>%{label}</b><br>%{percent}<br>%{value:,.1f}%<extra></extra>",
    ))

    apply_layout(fig, title, height=420)
    return fig


def plot_histogram(df, col, title="", nbins=30):
    if df is None or df.empty or col not in df.columns:
        return None

    plot_df = df[col].dropna()

    fig = px.histogram(
        plot_df,
        nbins=nbins,
        opacity=0.8,
        color_discrete_sequence=[COLORS["blue"]],
    )

    apply_layout(fig, title, height=380)
    fig.update_traces(
        marker_line_width=1,
        marker_line_color="rgba(255,255,255,0.3)",
        hovertemplate="<b>Intervalo</b>: %{x:,.2f}<br><b>Frequencia</b>: %{y}<extra></extra>",
    )
    return fig


def plot_dual_bar(df, cat_col, val1_col, val2_col, label1="", label2="", title=""):
    if df is None or df.empty:
        return None

    plot_df = df.dropna(subset=[val1_col, val2_col]).copy()
    if cat_col not in plot_df.columns:
        return None
    plot_df = plot_df.sort_values(val1_col, ascending=False).head(15)

    fig = go.Figure()
    fig.add_trace(go.Bar(
        y=plot_df[cat_col], x=plot_df[val1_col],
        orientation="h", name=label1,
        marker_color=COLORS["blue"],
        hovertemplate=f"<b>%{{y}}</b><br>{label1}: %{{x:,.2f}}<extra></extra>",
    ))
    fig.add_trace(go.Bar(
        y=plot_df[cat_col], x=plot_df[val2_col],
        orientation="h", name=label2,
        marker_color=COLORS["orange"],
        hovertemplate=f"<b>%{{y}}</b><br>{label2}: %{{x:,.2f}}<extra></extra>",
    ))

    apply_layout(fig, title, height=450)
    fig.update_layout(barmode="group", bargap=0.2)
    return fig
