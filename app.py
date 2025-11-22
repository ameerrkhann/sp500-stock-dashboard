import dash
from dash import html
import dash_bootstrap_components as dbc

app = dash.Dash(
    __name__,
    use_pages=True,
    external_stylesheets=[dbc.themes.SLATE],
    suppress_callback_exceptions=True,
)

navbar = dbc.NavbarSimple(
    brand="S&P 500 Stock Dashboard",
    brand_href="/",
    color="dark",
    dark=True,
    sticky="top",
    className="mb-4 shadow-sm",
    children=[
        dbc.NavItem(
            dbc.NavLink(
                page["name"],
                href=page["path"],
                active="exact",
                className="mx-1",
            )
        )
        for page in dash.page_registry.values()
    ],
)

app.layout = html.Div(
    className="app-bg",
    children=[
        navbar,
        dbc.Container(
            dash.page_container,
            fluid=True,
            className="py-4",
        ),
    ],
)

if __name__ == "__main__":
    app.run(debug=True)
