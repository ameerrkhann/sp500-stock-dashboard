import dash
from dash import html, dcc, Input, Output, callback
import dash_bootstrap_components as dbc
from helpers import get_avg_price_fig, get_volume_fig, get_kpis
from config import years

dash.register_page(__name__, path='/', name='Price & Volume')

layout = dbc.Container(
    fluid=True,
    className="page-container",
    children=[
        # Title + subtitle
        dbc.Row(
            dbc.Col(
                [
                    html.P(
                        "Data: S&P 500 daily prices from 2013–2018  .",
                        className="page-subtitle",
                    ),
                ],
                width=12,
            ),
        ),

        # Year dropdown
        dbc.Row(
            [
                dbc.Col(
                    [
                        html.Label("Select Year", className="input-label"),
                        dcc.Dropdown(
                            id="year-dropdown",
                            options=[{"label": y, "value": y} for y in years],
                            value=2017,
                            className="year-dropdown",
                            clearable=False,
                        ),
                    ],
                    md=4,
                    lg=3,
                ),
            ],
            className="mb-3",
        ),

        # KPI cards
        dbc.Row(id="kpi-row", className="mb-4"),

        # Average price chart
        dbc.Row(
            [
                dbc.Col(
                    dbc.Card(
                        [
                            dbc.CardHeader(
                                "Average Closing Price by Ticker",
                                className="card-header-text",
                            ),
                            dbc.CardBody(
                                dcc.Graph(
                                    id="avg-price-graph",
                                    className="graph-card",
                                )
                            ),
                        ],
                        className="mb-4 shadow-sm",
                    ),
                    width=12,
                ),
            ]
        ),

        # Volume chart
        dbc.Row(
            [
                dbc.Col(
                    dbc.Card(
                        [
                            dbc.CardHeader(
                                "Total Trading Volume by Ticker",
                                className="card-header-text",
                            ),
                            dbc.CardBody(
                                dcc.Graph(
                                    id="volume-graph",
                                    className="graph-card",
                                )
                            ),
                        ],
                        className="mb-4 shadow-sm",
                    ),
                    width=12,
                ),
            ]
        ),
    ],
)


@callback(
    [
        Output("avg-price-graph", "figure"),
        Output("volume-graph", "figure"),
        Output("kpi-row", "children"),
    ],
    Input("year-dropdown", "value"),
)
def update_graphs(selected_year):
    fig1 = get_avg_price_fig(selected_year)
    fig2 = get_volume_fig(selected_year)
    kpi_cards = get_kpis(selected_year)
    return fig1, fig2, kpi_cards
