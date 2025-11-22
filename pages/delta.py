import dash
from dash import html, dcc, Input, Output, callback
import dash_bootstrap_components as dbc
from helpers import get_delta_fig
from config import years

dash.register_page(__name__, name="Price Change %")

layout = dbc.Container(
    fluid=True,
    className="page-container",
    children=[
        dbc.Row(
            dbc.Col(
                html.H1("Year-on-Year Price Change", className="page-title"),
                width=12,
            ),
        ),

        dbc.Row(
            [
                dbc.Col(
                    [
                        html.Label("Select Year", className="input-label"),
                        dcc.Dropdown(
                            id="delta-year-dropdown",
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

        dbc.Row(
            [
                dbc.Col(
                    dbc.Card(
                        [
                            dbc.CardHeader(
                                "YoY % Change by Ticker",
                                className="card-header-text",
                            ),
                            dbc.CardBody(
                                dcc.Graph(
                                    id="delta-graph",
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
    Output("delta-graph", "figure"),
    Input("delta-year-dropdown", "value"),
)
def update_delta_graph(selected_year):
    return get_delta_fig(selected_year)
