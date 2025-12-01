import dash
from dash import html, dcc, Input, Output, State, callback
import numpy as np
import plotly.graph_objects as go

dash.register_page(__name__, path="/clase1", name="Laboratorio Interactivo", order=3)

# =====================================================
# LAYOUT PRINCIPAL
# =====================================================

layout = html.Div([

    html.H1("Simulador de Crecimiento Poblacional Regulado", style={
        "textAlign": "center",
        "color": "#1e293b",
        "marginBottom": "30px",
        "fontWeight": "700",
        "fontSize": "2.2rem"
    }),

    html.Div([  # CONTENEDOR PRINCIPAL FLEX

        # ------------------ PANEL DE CONFIGURACIÓN ------------------
        html.Div([

            html.H2("Configuración de Parámetros", style={
                "marginBottom": "25px",
                "textAlign": "center",
                "color": "#334155",
                "borderBottom": "2px solid #e2e8f0",
                "paddingBottom": "10px"
            }),

            html.Div([
                html.Label("Población Inicial P₀:", style={
                    "fontWeight": "600",
                    "marginBottom": "8px",
                    "color": "#475569",
                    "display": "block"
                }),
                dcc.Input(
                    id="input-p0",
                    type="number",
                    value=200,
                    min=1,
                    max=10000,
                    style={
                        "width": "100%",
                        "padding": "12px",
                        "border": "2px solid #e2e8f0",
                        "borderRadius": "8px",
                        "fontSize": "16px",
                        "transition": "border-color 0.3s ease"
                    }
                ),
                html.Small("Número inicial de individuos en la población", style={
                    "color": "#64748b",
                    "fontSize": "12px",
                    "marginTop": "5px",
                    "display": "block"
                })
            ], style={"marginBottom": "20px"}),

            html.Div([
                html.Label("Tasa de Crecimiento Intrínseco (r):", style={
                    "fontWeight": "600",
                    "marginBottom": "8px",
                    "color": "#475569",
                    "display": "block"
                }),
                dcc.Input(
                    id="input-r",
                    type="number",
                    value=0.04,
                    min=0.001,
                    max=1.0,
                    step=0.01,
                    style={
                        "width": "100%",
                        "padding": "12px",
                        "border": "2px solid #e2e8f0",
                        "borderRadius": "8px",
                        "fontSize": "16px"
                    }
                ),
                html.Small("Potencial reproductivo por unidad de tiempo", style={
                    "color": "#64748b",
                    "fontSize": "12px",
                    "marginTop": "5px",
                    "display": "block"
                })
            ], style={"marginBottom": "20px"}),

            html.Div([
                html.Label("Capacidad de Carga Ambiental (K):", style={
                    "fontWeight": "600",
                    "marginBottom": "8px",
                    "color": "#475569",
                    "display": "block"
                }),
                dcc.Input(
                    id="input-k",
                    type="number",
                    value=750,
                    min=100,
                    max=10000,
                    style={
                        "width": "100%",
                        "padding": "12px",
                        "border": "2px solid #e2e8f0",
                        "borderRadius": "8px",
                        "fontSize": "16px"
                    }
                ),
                html.Small("Límite máximo sostenible del ecosistema", style={
                    "color": "#64748b",
                    "fontSize": "12px",
                    "marginTop": "5px",
                    "display": "block"
                })
            ], style={"marginBottom": "20px"}),

            html.Div([
                html.Label("Horizonte Temporal de Simulación:", style={
                    "fontWeight": "600",
                    "marginBottom": "8px",
                    "color": "#475569",
                    "display": "block"
                }),
                dcc.Input(
                    id="input-t",
                    type="number",
                    value=100,
                    min=10,
                    max=1000,
                    style={
                        "width": "100%",
                        "padding": "12px",
                        "border": "2px solid #e2e8f0",
                        "borderRadius": "8px",
                        "fontSize": "16px"
                    }
                ),
                html.Small("Duración total del periodo de observación", style={
                    "color": "#64748b",
                    "fontSize": "12px",
                    "marginTop": "5px",
                    "display": "block"
                })
            ], style={"marginBottom": "30px"}),

            html.Button(
                "🚀 Ejecutar Simulación",
                id="btn-generar",
                style={
                    "width": "100%",
                    "padding": "15px",
                    "backgroundColor": "#3b82f6",
                    "color": "white",
                    "border": "none",
                    "borderRadius": "10px",
                    "cursor": "pointer",
                    "fontSize": "18px",
                    "fontWeight": "600",
                    "transition": "all 0.3s ease",
                    "boxShadow": "0 4px 6px rgba(59, 130, 246, 0.3)"
                }
            ),

            html.Div([
                html.H4("Formulación Matemática", style={
                    "color": "#334155",
                    "marginBottom": "15px",
                    "marginTop": "30px"
                }),
                dcc.Markdown("""
                **Ecuación Logística:**
                $$
                P(t) = \\frac{P_0 K e^{rt}}{(K - P_0) + P_0 e^{rt}}
                $$

                **Interpretación:**
                - **P(t)**: Población en el tiempo t
                - **P₀**: Población inicial
                - **r**: Tasa de crecimiento
                - **K**: Capacidad de carga
                """, mathjax=True)
            ], style={
                "marginTop": "25px",
                "padding": "20px",
                "backgroundColor": "#f8fafc",
                "borderRadius": "8px",
                "border": "1px solid #e2e8f0"
            })

        ], style={
            "flex": "35%",
            "padding": "30px",
            "backgroundColor": "white",
            "borderRadius": "12px",
            "boxShadow": "0 4px 6px rgba(0, 0, 0, 0.05)",
            "border": "1px solid #e2e8f0"
        }),

        # ------------------ PANEL DE VISUALIZACIÓN ------------------
        html.Div([

            html.H2("Visualización de Resultados", style={
                "textAlign": "center",
                "marginBottom": "25px",
                "color": "#334155",
                "borderBottom": "2px solid #e2e8f0",
                "paddingBottom": "10px"
            }),

            dcc.Graph(
                id="graph-output",
                style={"height": "600px"}
            ),

            html.Div(id="estadisticas-output", style={
                "marginTop": "20px",
                "padding": "15px",
                "backgroundColor": "#f0f9ff",
                "border": "1px solid #bae6fd",
                "borderRadius": "8px",
                "fontSize": "14px"
            })

        ], style={
            "flex": "65%",
            "padding": "30px",
            "backgroundColor": "white",
            "borderRadius": "12px",
            "boxShadow": "0 4px 6px rgba(0, 0, 0, 0.05)",
            "border": "1px solid #e2e8f0"
        }),

    ], style={
        "display": "flex",
        "gap": "30px",
        "width": "100%",
        "maxWidth": "1400px",
        "margin": "0 auto"
    })

], style={
    "padding": "30px",
    "width": "100%",
    "minHeight": "100vh",
    "backgroundColor": "#f8fafc",
    "fontFamily": "'Segoe UI', system-ui, sans-serif"
})


@callback(
    [Output("graph-output", "figure"),
     Output("estadisticas-output", "children")],
    Input("btn-generar", "n_clicks"),
    [State("input-p0", "value"),
     State("input-r", "value"),
     State("input-k", "value"),
     State("input-t", "value")],
    prevent_initial_call=False
)
def actualizar_simulacion(n_clicks, P0, r, K, t_max):
    # Validación de parámetros
    if None in [P0, r, K, t_max]:
        fig = go.Figure()
        fig.update_layout(
            title="Configuración Incompleta",
            annotations=[dict(
                text="Por favor, completa todos los parámetros",
                x=0.5, y=0.5, showarrow=False,
                font=dict(size=16, color="gray")
            )]
        )
        return fig, "⏳ Esperando configuración completa..."

    # Generar datos de simulación
    t = np.linspace(0, t_max, 200)
    P = (P0 * K * np.exp(r * t)) / ((K - P0) + P0 * np.exp(r * t))

    # Crear figura
    fig = go.Figure()

    # Traza principal de población
    fig.add_trace(go.Scatter(
        x=t, y=P,
        mode="lines",
        name="Población P(t)",
        line=dict(color="#3b82f6", width=4),
        hovertemplate="<b>Tiempo</b>: %{x:.1f}<br><b>Población</b>: %{y:.1f}<extra></extra>",
        fill='tozeroy',
        fillcolor='rgba(59, 130, 246, 0.1)'
    ))

    # Línea de capacidad de carga
    fig.add_trace(go.Scatter(
        x=[0, t_max],
        y=[K, K],
        mode="lines",
        name=f"Capacidad de Carga (K={K})",
        line=dict(color="#ef4444", dash="dash", width=2),
        hovertemplate="<b>Límite ambiental</b>: %{y} individuos<extra></extra>"
    ))

    # Punto de población inicial
    fig.add_trace(go.Scatter(
        x=[0], y=[P0],
        mode="markers+text",
        name="Población Inicial",
        marker=dict(color="#10b981", size=12, symbol="circle"),
        text=["P₀"],
        textposition="top center",
        hovertemplate="<b>Población inicial</b>: %{y} individuos<extra></extra>"
    ))

    # Configuración del layout
    fig.update_layout(
        title={
            'text': "<b>Dinámica del Crecimiento Poblacional Regulado</b>",
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 24}
        },
        xaxis_title="Tiempo (unidades)",
        yaxis_title="Tamaño Poblacional P(t)",
        height=550,
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(family="Segoe UI, sans-serif", size=14),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            bgcolor="rgba(255,255,255,0.9)"
        ),
        margin=dict(l=60, r=40, t=80, b=60),
        hovermode="x unified"
    )

    # Calcular estadísticas
    poblacion_final = P[-1]
    porcentaje_k = (poblacion_final / K) * 100
    tiempo_estabilizacion = t[np.argmax(P >= 0.95 * K)] if np.any(P >= 0.95 * K) else t_max

    estadisticas = html.Div([
        html.H4("📊 Resumen de la Simulación", style={"marginBottom": "10px", "color": "#0369a1"}),
        html.Ul([
            html.Li(f"Población inicial: {P0} individuos"),
            html.Li(f"Población final: {poblacion_final:.1f} individuos"),
            html.Li(f"Porcentaje de capacidad de carga alcanzado: {porcentaje_k:.1f}%"),
            html.Li(f"Tiempo para alcanzar 95% de K: {tiempo_estabilizacion:.1f} unidades")
        ], style={"margin": "0", "paddingLeft": "20px"})
    ])

    return fig, estadisticas