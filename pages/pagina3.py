import dash
from dash import dcc, html, Input, Output, callback_context
import numpy as np
import plotly.graph_objects as go

# Registrar esta página
dash.register_page(__name__, path='/pagina3', name="Simulador Interactivo", order=4)

# === LAYOUT ===
layout = html.Div(style={
    'fontFamily': 'Segoe UI, system-ui, sans-serif',
    'backgroundColor': '#f8fafc',
    'padding': '30px',
    'minHeight': '100vh'
}, children=[

    html.H1("Simulador de Dinámica Poblacional", style={
        'textAlign': 'center',
        'color': '#1e293b',
        'marginBottom': '30px',
        'fontWeight': '700',
        'fontSize': '32px'
    }),

    html.Div(style={
        'display': 'flex',
        'justifyContent': 'space-between',
        'gap': '30px'
    }, children=[

        # === PANEL DE CONTROL ===
        html.Div([
            html.H3("Panel de Control", style={
                'textAlign': 'center',
                'marginBottom': '25px',
                'color': '#334155',
                'borderBottom': '2px solid #e2e8f0',
                'paddingBottom': '10px'
            }),

            # Población inicial P(0)
            html.Div([
                html.Label("Población Inicial P(0)", style={
                    'fontWeight': '600',
                    'color': '#475569',
                    'marginBottom': '8px',
                    'display': 'block'
                }),
                dcc.Input(
                    id='input-P0',
                    type='number',
                    value=400,
                    min=1,
                    max=10000,
                    style={
                        'width': '100%',
                        'padding': '10px',
                        'border': '2px solid #e2e8f0',
                        'borderRadius': '6px',
                        'marginBottom': '10px',
                        'fontSize': '14px'
                    }
                ),
                dcc.Slider(
                    id='slider-P0',
                    min=100,
                    max=1000,
                    step=10,
                    value=400,
                    tooltip={"placement": "bottom", "always_visible": True},
                    marks={100: '100', 500: '500', 1000: '1000'},
                    className='custom-slider'
                )
            ], style={'marginBottom': '25px'}),

            # Tasa de crecimiento r
            html.Div([
                html.Label("Tasa de Crecimiento Intrínseco (r)", style={
                    'fontWeight': '600',
                    'color': '#475569',
                    'marginBottom': '8px',
                    'display': 'block'
                }),
                dcc.Input(
                    id='input-r',
                    type='number',
                    value=0.08,
                    step=0.01,
                    min=0.001,
                    max=1.0,
                    style={
                        'width': '100%',
                        'padding': '10px',
                        'border': '2px solid #e2e8f0',
                        'borderRadius': '6px',
                        'marginBottom': '10px',
                        'fontSize': '14px'
                    }
                ),
                dcc.Slider(
                    id='slider-r',
                    min=0.01,
                    max=0.2,
                    step=0.005,
                    value=0.08,
                    tooltip={"placement": "bottom", "always_visible": True},
                    marks={0.01: '0.01', 0.1: '0.1', 0.2: '0.2'}
                )
            ], style={'marginBottom': '25px'}),

            # Capacidad de carga K
            html.Div([
                html.Label("Capacidad de Carga Ambiental (K)", style={
                    'fontWeight': '600',
                    'color': '#475569',
                    'marginBottom': '8px',
                    'display': 'block'
                }),
                dcc.Input(
                    id='input-K',
                    type='number',
                    value=750,
                    min=100,
                    max=5000,
                    style={
                        'width': '100%',
                        'padding': '10px',
                        'border': '2px solid #e2e8f0',
                        'borderRadius': '6px',
                        'marginBottom': '10px',
                        'fontSize': '14px'
                    }
                ),
                dcc.Slider(
                    id='slider-K',
                    min=200,
                    max=1500,
                    step=10,
                    value=750,
                    tooltip={"placement": "bottom", "always_visible": True},
                    marks={200: '200', 800: '800', 1500: '1500'}
                )
            ], style={'marginBottom': '25px'}),

            # Horizonte temporal
            html.Div([
                html.Label("Horizonte Temporal de Simulación", style={
                    'fontWeight': '600',
                    'color': '#475569',
                    'marginBottom': '8px',
                    'display': 'block'
                }),
                dcc.Input(
                    id='input-tmax',
                    type='number',
                    value=200,
                    min=10,
                    max=1000,
                    style={
                        'width': '100%',
                        'padding': '10px',
                        'border': '2px solid #e2e8f0',
                        'borderRadius': '6px',
                        'marginBottom': '10px',
                        'fontSize': '14px'
                    }
                ),
                dcc.Slider(
                    id='slider-tmax',
                    min=50,
                    max=500,
                    step=10,
                    value=200,
                    tooltip={"placement": "bottom", "always_visible": True},
                    marks={50: '50', 250: '250', 500: '500'}
                )
            ], style={'marginBottom': '30px'}),

            # Selector de modelos
            html.Div([
                html.Label("Selección de Modelos", style={
                    'fontWeight': '600',
                    'color': '#475569',
                    'marginBottom': '15px',
                    'display': 'block'
                }),
                dcc.Checklist(
                    id='model-select',
                    options=[
                        {'label': ' Modelo Logístico', 'value': 'log'},
                        {'label': ' Modelo Exponencial', 'value': 'exp'}
                    ],
                    value=['log'],
                    labelStyle={'display': 'block', 'marginBottom': '8px'},
                    style={'marginBottom': '20px'}
                )
            ]),

            # Panel de ecuaciones
            html.Div([
                html.H4("Formulación Matemática", style={
                    'color': '#334155',
                    'marginBottom': '15px',
                    'fontSize': '16px'
                }),
                html.Div([
                    dcc.Markdown(
                        "**Crecimiento Logístico:**  \n"
                        "$$\\frac{dP}{dt} = rP\\left(1 - \\frac{P}{K}\\right)$$",
                        mathjax=True,
                        style={'marginBottom': '15px'}
                    ),
                    dcc.Markdown(
                        "**Crecimiento Exponencial:**  \n"
                        "$$\\frac{dP}{dt} = rP$$",
                        mathjax=True
                    )
                ], style={
                    'backgroundColor': '#f1f5f9',
                    'padding': '15px',
                    'borderRadius': '8px',
                    'border': '1px solid #e2e8f0'
                })
            ], style={'marginBottom': '25px'}),

            # Botón de simulación
            html.Button(
                "🔄 Ejecutar Simulación",
                id='btn-simulate',
                n_clicks=0,
                style={
                    'width': '100%',
                    'backgroundColor': '#3b82f6',
                    'color': 'white',
                    'padding': '12px 20px',
                    'border': 'none',
                    'borderRadius': '8px',
                    'fontSize': '16px',
                    'fontWeight': '600',
                    'cursor': 'pointer',
                    'transition': 'all 0.3s ease'
                }
            )

        ], style={
            'width': '35%',
            'padding': '30px',
            'border': '2px solid #e2e8f0',
            'borderRadius': '12px',
            'backgroundColor': '#ffffff',
            'boxShadow': '0 4px 6px rgba(0, 0, 0, 0.05)'
        }),

        # === PANEL DE VISUALIZACIÓN ===
        html.Div([
            html.H3("Resultados de la Simulación", style={
                'textAlign': 'center',
                'color': '#334155',
                'marginBottom': '20px',
                'borderBottom': '2px solid #e2e8f0',
                'paddingBottom': '10px'
            }),
            dcc.Graph(
                id='population-simulation-plot',
                style={
                    'height': '75vh',
                    'width': '100%',
                    'border': '2px solid #e2e8f0',
                    'borderRadius': '12px',
                    'backgroundColor': 'white',
                    'padding': '10px'
                }
            ),
            html.Div(id='simulation-info', style={
                'marginTop': '15px',
                'padding': '15px',
                'backgroundColor': '#f0f9ff',
                'border': '1px solid #bae6fd',
                'borderRadius': '8px',
                'fontSize': '14px',
                'color': '#0369a1'
            })
        ], style={'width': '62%'})
    ])
])


# === CALLBACK PARA SINCRONIZACIÓN DE CONTROLES ===
@dash.callback(
    [Output('input-P0', 'value'),
     Output('slider-P0', 'value'),
     Output('input-r', 'value'),
     Output('slider-r', 'value'),
     Output('input-K', 'value'),
     Output('slider-K', 'value'),
     Output('input-tmax', 'value'),
     Output('slider-tmax', 'value')],
    [Input('input-P0', 'value'),
     Input('slider-P0', 'value'),
     Input('input-r', 'value'),
     Input('slider-r', 'value'),
     Input('input-K', 'value'),
     Input('slider-K', 'value'),
     Input('input-tmax', 'value'),
     Input('slider-tmax', 'value')]
)
def sync_controls(inp_P0, sld_P0, inp_r, sld_r, inp_K, sld_K, inp_tmax, sld_tmax):
    ctx = callback_context
    if not ctx.triggered:
        return inp_P0, sld_P0, inp_r, sld_r, inp_K, sld_K, inp_tmax, sld_tmax

    triggered_id = ctx.triggered[0]['prop_id']

    # Sincronización bidireccional para cada parámetro
    if 'slider-P0' in triggered_id:
        inp_P0 = sld_P0
    elif 'input-P0' in triggered_id:
        sld_P0 = inp_P0

    if 'slider-r' in triggered_id:
        inp_r = sld_r
    elif 'input-r' in triggered_id:
        sld_r = inp_r

    if 'slider-K' in triggered_id:
        inp_K = sld_K
    elif 'input-K' in triggered_id:
        sld_K = inp_K

    if 'slider-tmax' in triggered_id:
        inp_tmax = sld_tmax
    elif 'input-tmax' in triggered_id:
        sld_tmax = inp_tmax

    return inp_P0, sld_P0, inp_r, sld_r, inp_K, sld_K, inp_tmax, sld_tmax


# === CALLBACK PRINCIPAL DE SIMULACIÓN ===
@dash.callback(
    [Output('population-simulation-plot', 'figure'),
     Output('simulation-info', 'children')],
    [Input('input-P0', 'value'),
     Input('input-r', 'value'),
     Input('input-K', 'value'),
     Input('input-tmax', 'value'),
     Input('model-select', 'value'),
     Input('btn-simulate', 'n_clicks')]
)
def update_simulation(P0, r, K, tmax, modelos, n_simulate):
    ctx = callback_context
    triggered = ctx.triggered[0]['prop_id'] if ctx.triggered else ''

    # Estado inicial - mostrar instrucciones
    if 'btn-simulate' not in triggered or n_simulate == 0:
        fig = go.Figure()
        fig.update_layout(
            title="<b>Simulador de Dinámica Poblacional</b><br><sub>Configura los parámetros y ejecuta la simulación</sub>",
            xaxis_title="Tiempo (unidades)",
            yaxis_title="Tamaño Poblacional P(t)",
            template="plotly_white",
            margin=dict(l=60, r=40, t=80, b=60),
            annotations=[dict(
                text="🎛️ Ajusta los parámetros en el panel de control y presiona 'Ejecutar Simulación'",
                xref="paper", yref="paper",
                x=0.5, y=0.5, showarrow=False,
                font=dict(size=16, color="#64748b"),
                bgcolor="rgba(255,255,255,0.9)",
                bordercolor="#e2e8f0",
                borderwidth=1,
                borderpad=10
            )]
        )
        return fig, "⏳ Esperando configuración inicial..."

    # Ejecutar simulación
    try:
        P0, r, K, tmax = float(P0), float(r), float(K), float(tmax)
    except (TypeError, ValueError):
        error_fig = go.Figure()
        error_fig.update_layout(
            title="<b>Error en los parámetros</b>",
            annotations=[dict(text="Verifica que todos los valores sean numéricos válidos", 
                            x=0.5, y=0.5, showarrow=False)]
        )
        return error_fig, "❌ Error: Verifica los valores ingresados"

    # Generar datos de simulación
    t = np.linspace(0, tmax, 300)
    fig = go.Figure()

    # Modelo Logístico
    if 'log' in modelos:
        P_logistic = K / (1 + ((K - P0) / P0) * np.exp(-r * t))
        fig.add_trace(go.Scatter(
            x=t, y=P_logistic, mode='lines', name='Crecimiento Logístico',
            line=dict(color='#3b82f6', width=3),
            hovertemplate='<b>Tiempo</b>: %{x:.1f}<br><b>Población</b>: %{y:.1f}<extra></extra>'
        ))

    # Modelo Exponencial
    if 'exp' in modelos:
        P_exponential = P0 * np.exp(r * t)
        fig.add_trace(go.Scatter(
            x=t, y=P_exponential, mode='lines', name='Crecimiento Exponencial',
            line=dict(color='#ef4444', width=3, dash='dash'),
            hovertemplate='<b>Tiempo</b>: %{x:.1f}<br><b>Población</b>: %{y:.1f}<extra></extra>'
        ))

    # Configuración del gráfico
    fig.update_layout(
        title="<b>Comparativa de Modelos Poblacionales</b>",
        xaxis_title="Tiempo (unidades)",
        yaxis_title="Tamaño Poblacional P(t)",
        template="plotly_white",
        margin=dict(l=60, r=40, t=80, b=60),
        legend=dict(x=0.02, y=0.98, bgcolor='rgba(255,255,255,0.9)'),
        hovermode='x unified'
    )

    # Ajustar rangos de ejes
    y_max = max(P0, K) * 1.2
    if 'exp' in modelos:
        y_max = max(y_max, P0 * np.exp(r * tmax) * 1.1)
    
    fig.update_xaxes(range=[0, tmax])
    fig.update_yaxes(range=[0, y_max])

    # Información de la simulación
    info_text = f"✅ Simulación ejecutada | P₀={P0} | r={r} | K={K} | t={tmax} | Modelos: {len(modelos)}"

    return fig, info_text