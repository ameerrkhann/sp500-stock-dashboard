import pandas as pd
import plotly.express as px
import dash_bootstrap_components as dbc
from dash import html

from config import chart_height, bar_colors


# ---- shared layout helper ----------------------------------------------------
def _base_layout(fig, xaxis_title, yaxis_title):
    fig.update_layout(
        template="plotly_dark",
        title_x=0.5,
        xaxis_title=xaxis_title,
        yaxis_title=yaxis_title,
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        margin=dict(l=60, r=30, t=60, b=40),
    )
    return fig


# ---- charts -------------------------------------------------------------------
def get_avg_price_fig(selected_year: int):
    df = pd.read_csv(f"processed_data/avg_price_{selected_year}.csv")
    # show top 30 tickers by average price
    df = df.sort_values("avg_close", ascending=False).head(30)

    fig = px.bar(
        df,
        x="avg_close",
        y="Name",
        orientation="h",
        title=f"Top 30 Average Closing Prices – {selected_year}",
        labels={"avg_close": "Average Close Price ($)", "Name": "Ticker"},
        color_discrete_sequence=[bar_colors["avg_close"]],
        height=chart_height,
    )
    return _base_layout(fig, "Average Close Price ($)", "Ticker")


def get_volume_fig(selected_year: int):
    df = pd.read_csv(f"processed_data/volume_{selected_year}.csv")
    # top 30 tickers by total volume
    df = df.sort_values("total_volume", ascending=False).head(30)

    fig = px.bar(
        df,
        x="total_volume",
        y="Name",
        orientation="h",
        title=f"Top 30 Total Trading Volume – {selected_year}",
        labels={"total_volume": "Total Volume (shares)", "Name": "Ticker"},
        color_discrete_sequence=[bar_colors["total_volume"]],
        height=chart_height,
    )
    return _base_layout(fig, "Total Volume (shares)", "Ticker")


def get_delta_fig(selected_year: int):
    df = pd.read_csv(f"processed_data/delta_{selected_year}.csv")
    # top 30 by absolute % move
    df = df.assign(abs_move=df["price_delta_pct"].abs())
    df = df.sort_values("abs_move", ascending=False).head(30)

    fig = px.bar(
        df,
        x="price_delta_pct",
        y="Name",
        orientation="h",
        title=f"Top 30 YoY Price Change – {selected_year}",
        labels={"price_delta_pct": "Price Change (%)", "Name": "Ticker"},
        color_discrete_sequence=[bar_colors["price_delta"]],
        height=chart_height,
    )
    return _base_layout(fig, "YoY Price Change (%)", "Ticker")


# ---- KPI cards ---------------------------------------------------------------
def get_kpis(selected_year: int):
    """Return three KPI cards: top gainer, top loser, highest avg price."""
    delta_df = pd.read_csv(f"processed_data/delta_{selected_year}.csv")
    avg_df = pd.read_csv(f"processed_data/avg_price_{selected_year}.csv")

    top = delta_df.sort_values("price_delta_pct", ascending=False).iloc[0]
    worst = delta_df.sort_values("price_delta_pct", ascending=True).iloc[0]
    high = avg_df.sort_values("avg_close", ascending=False).iloc[0]

    def _kpi_card(title: str, main: str, sub: str):
        return dbc.Col(
            dbc.Card(
                dbc.CardBody(
                    [
                        html.Div(title, className="kpi-title"),
                        html.H4(main, className="kpi-value"),
                        html.Div(sub, className="kpi-subtitle"),
                    ]
                ),
                className="shadow-sm",
            ),
            md=4,
            xs=12,
        )

    return [
        _kpi_card(
            "Top Gainer",
            top["Name"],
            f"{top['price_delta_pct']:.1f}% YoY",
        ),
        _kpi_card(
            "Top Loser",
            worst["Name"],
            f"{worst['price_delta_pct']:.1f}% YoY",
        ),
        _kpi_card(
            "Highest Avg Price",
            high["Name"],
            f"${high['avg_close']:.2f}",
        ),
    ]
