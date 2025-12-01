import dash
from dash import html, dcc, callback, Input, Output, State
import plotly.graph_objects as go
import requests
from datetime import datetime

# === Registro de página ===
dash.register_page(__name__, path="/pagina7", name="Covid-19 Plus", order=9)

# === Función utilitaria ===
def fmt(n):
    try: 
        return f"{int(n):,}"
    except:
        return "N/A"

# === API ===
def datos_actuales(pais):
    try:
        url = f"https://disease.sh/v3/covid-19/countries/{pais}"
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        return r.json()
    except:
        return None

def datos_historicos(pais, dias):
    try:
        url = f"https://disease.sh/v3/covid-19/historical/{pais}"
        params = {"lastdays": dias}
        r = requests.get(url, params=params, timeout=10)
        r.raise_for_status()
        return r.json()
    except:
        return None

# ======================================================
# =====================  LAYOUT  ========================
# ======================================================

layout = html.Div(style={
    "padding": "25px",
    "fontFamily": "Segoe UI, sans-serif",
    "backgroundColor": "#f4f5f7"
}, children=[

    html.H2("Covid-19 Global Monitor", style={
        "textAlign": "center",
        "fontWeight": "700",
        "marginBottom": "25px"
    }),

    # Controles
    html.Div(style={
        "display": "flex",
        "gap": "20px",
        "justifyContent": "center",
        "flexWrap": "wrap",
        "marginBottom": "35px"
    }, children=[

        dcc.Dropdown(
            id="pais-c2",
            options=[
                {"label": "Perú", "value": "Peru"},
                {"label": "Colombia", "value": "Colombia"},
                {"label": "Brasil", "value": "Brazil"},
                {"label": "Argentina", "value": "Argentina"},
                {"label": "Estados Unidos", "value": "USA"},
            ],
            value="Peru",
            style={"width": "240px"}
        ),

        dcc.Dropdown(
            id="dias-c2",
            options=[
                {"label": "15 días", "value": 15},
                {"label": "30 días", "value": 30},
                {"label": "60 días", "value": 60},
                {"label": "120 días", "value": 120},
                {"label": "Todo el histórico", "value": "all"},
            ],
            value=60,
            style={"width": "240px"}
        ),

        html.Button(
            "Actualizar",
            id="btn-c2",
            style={
                "backgroundColor": "#3949ab",
                "color": "white",
                "border": "none",
                "padding": "10px 22px",
                "borderRadius": "8px",
                "cursor": "pointer",
                "fontSize": "15px",
                "fontWeight": "600"
            }
        )
    ]),

    # TARJETAS
    html.Div(id="tarjetas-c2", style={
        "display": "grid",
        "gridTemplateColumns": "repeat(auto-fit, minmax(220px, 1fr))",
        "gap": "20px",
        "marginBottom": "30px"
    }),

    # GRÁFICO
    dcc.Graph(
        id="graf-c2",
        style={"backgroundColor": "white", "borderRadius": "10px", "padding": "10px"}
    ),

    # ACTUALIZADO
    html.P(id="actualizado-c2", style={"marginTop": "15px", "textAlign": "center", "color": "#555"})
])


# ======================================================
# ===================== CALLBACK ========================
# ======================================================

@callback(
    Output("tarjetas-c2", "children"),
    Output("graf-c2", "figure"),
    Output("actualizado-c2", "children"),
    Input("btn-c2", "n_clicks"),
    State("pais-c2", "value"),
    State("dias-c2", "value"),
    prevent_initial_call=False
)
def actualizar_dashboard(n, pais, dias):

    actual = datos_actuales(pais)
    hist = datos_historicos(pais, dias)

    if not actual or not hist:
        fig = go.Figure()
        fig.add_annotation(text="No hay datos disponibles", x=0.5, y=0.5, showarrow=False)
        return [], fig, "Error cargando datos."

    # ---------------- TARJETAS ----------------
    cards = [

        html.Div([
            html.H4("Casos Totales", style={"color": "#1a237e"}),
            html.H2(fmt(actual.get("cases")), style={"color": "#0d47a1"})
        ], style={
            "background": "#e3f2fd",
            "padding": "15px",
            "borderRadius": "10px",
            "textAlign": "center"
        }),

        html.Div([
            html.H4("Nuevos Casos", style={"color": "#c62828"}),
            html.H2(fmt(actual.get("todayCases")), style={"color": "#8e0000"})
        ], style={
            "background": "#ffebee",
            "padding": "15px",
            "borderRadius": "10px",
            "textAlign": "center"
        }),

        html.Div([
            html.H4("Muertes Totales", style={"color": "#4e342e"}),
            html.H2(fmt(actual.get("deaths")), style={"color": "#212121"})
        ], style={
            "background": "#efebe9",
            "padding": "15px",
            "borderRadius": "10px",
            "textAlign": "center"
        }),

        html.Div([
            html.H4("Recuperados", style={"color": "#1b5e20"}),
            html.H2(fmt(actual.get("recovered")), style={"color": "#1b5e20"})
        ], style={
            "background": "#e8f5e9",
            "padding": "15px",
            "borderRadius": "10px",
            "textAlign": "center"
        }),
    ]

    # ---------------- GRÁFICO ----------------

    timeline = hist.get("timeline", {})
    fechas = list(timeline.get("cases", {}).keys())
    fechas_dt = [datetime.strptime(f, "%m/%d/%y") for f in fechas]

    fig = go.Figure()

    # Línea de casos
    fig.add_trace(go.Scatter(
        x=fechas_dt,
        y=list(timeline["cases"].values()),
        mode="lines",
        name="Casos Totales",
        line=dict(color="#3949ab", width=3)
    ))

    # Barras de muertes
    fig.add_trace(go.Bar(
        x=fechas_dt,
        y=list(timeline["deaths"].values()),
        name="Muertes Totales",
        opacity=0.45
    ))

    fig.update_layout(
        title=f"Evolución Covid-19 — {pais}",
        xaxis_title="Fecha",
        yaxis_title="Personas",
        barmode="overlay",
        plot_bgcolor="white",
        paper_bgcolor="white",
        font=dict(family="Segoe UI", size=13)
    )

    return cards, fig, f"Datos actualizados para {pais}."
