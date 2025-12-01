import dash
from dash import dcc, html, Input, Output, callback_context
import numpy as np
import plotly.graph_objects as go

# Registrar esta página
dash.register_page(__name__, path='/pagina4', name="Simulador Epidemiológico SIR", order=6)

# === LAYOUT ===
layout = html.Div(style={
    'fontFamily': 'Segoe UI, system-ui, sans-serif',
    'backgroundColor': '#f8fafc',
    'padding': '30px',
    'minHeight': '100vh'
}, children=[

    html.H1("Modelo Epidemiológico SIR", style={
        'textAlign': 'center',
        'color': '#1e293b',
        'marginBottom': '30px',
        'fontWeight': '700',
        'fontSize': '2.5rem'
    }),

    html.Div(style={
        'display': 'flex',
        'justifyContent': 'space-between',
        'gap': '30px',
        'maxWidth': '1400px',
        'margin': '0 auto'
    }, children=[

        # === PANEL DE CONTROL DE PARÁMETROS ===
        html.Div([
            html.H2("Configuración del Modelo", style={
                'textAlign': 'center',
                'marginBottom': '25px',
                'color': '#334155',
                'borderBottom': '2px solid #e2e8f0',
                'paddingBottom': '10px'
            }),

            # Población total
            html.Div([
                html.Label("Población Total (N)", style={
                    'fontWeight': '600',
                    'color': '#475569',
                    'marginBottom': '8px',
                    'display': 'block'
                }),
                dcc.Input(
                    id='input-N',
                    type='number',
                    value=1000,
                    min=100,
                    max=1000000,
                    style={
                        'width': '100%',
                        'padding': '12px',
                        'border': '2px solid #e2e8f0',
                        'borderRadius': '8px',
                        'fontSize': '16px',
                        'marginBottom': '5px'
                    }
                ),
                html.Small("Número total de individuos en la población", style={
                    'color': '#64748b',
                    'fontSize': '12px'
                })
            ], style={'marginBottom': '20px'}),

            # Tasa de transmisión
            html.Div([
                html.Label("Tasa de Transmisión (β)", style={
                    'fontWeight': '600',
                    'color': '#475569',
                    'marginBottom': '8px',
                    'display': 'block'
                }),
                dcc.Input(
                    id='input-beta',
                    type='number',
                    value=0.22,
                    step=0.01,
                    min=0.01,
                    max=2.0,
                    style={
                        'width': '100%',
                        'padding': '12px',
                        'border': '2px solid #e2e8f0',
                        'borderRadius': '8px',
                        'fontSize': '16px',
                        'marginBottom': '5px'
                    }
                ),
                html.Small("Probabilidad de contagio por contacto entre S e I", style={
                    'color': '#64748b',
                    'fontSize': '12px'
                })
            ], style={'marginBottom': '20px'}),

            # Tasa de recuperación
            html.Div([
                html.Label("Tasa de Recuperación (γ)", style={
                    'fontWeight': '600',
                    'color': '#475569',
                    'marginBottom': '8px',
                    'display': 'block'
                }),
                dcc.Input(
                    id='input-gamma',
                    type='number',
                    value=0.1,
                    step=0.01,
                    min=0.01,
                    max=1.0,
                    style={
                        'width': '100%',
                        'padding': '12px',
                        'border': '2px solid #e2e8f0',
                        'borderRadius': '8px',
                        'fontSize': '16px',
                        'marginBottom': '5px'
                    }
                ),
                html.Small("Inverso del periodo promedio de infección", style={
                    'color': '#64748b',
                    'fontSize': '12px'
                })
            ], style={'marginBottom': '20px'}),

            # Infectados iniciales
            html.Div([
                html.Label("Infectados Iniciales (I₀)", style={
                    'fontWeight': '600',
                    'color': '#475569',
                    'marginBottom': '8px',
                    'display': 'block'
                }),
                dcc.Input(
                    id='input-I0',
                    type='number',
                    value=1,
                    min=1,
                    max=1000,
                    style={
                        'width': '100%',
                        'padding': '12px',
                        'border': '2px solid #e2e8f0',
                        'borderRadius': '8px',
                        'fontSize': '16px',
                        'marginBottom': '5px'
                    }
                ),
                html.Small("Número inicial de individuos infectados", style={
                    'color': '#64748b',
                    'fontSize': '12px'
                })
            ], style={'marginBottom': '20px'}),

            # Tiempo de simulación
            html.Div([
                html.Label("Horizonte Temporal (días)", style={
                    'fontWeight': '600',
                    'color': '#475569',
                    'marginBottom': '8px',
                    'display': 'block'
                }),
                dcc.Input(
                    id='input-tmax',
                    type='number',
                    value=100,
                    min=10,
                    max=500,
                    style={
                        'width': '100%',
                        'padding': '12px',
                        'border': '2px solid #e2e8f0',
                        'borderRadius': '8px',
                        'fontSize': '16px',
                        'marginBottom': '5px'
                    }
                ),
                html.Small("Duración total de la simulación en días", style={
                    'color': '#64748b',
                    'fontSize': '12px'
                })
            ], style={'marginBottom': '25px'}),

            # Panel de ecuaciones
            html.Div([
                html.H3("Formulación Matemática", style={
                    'color': '#334155',
                    'marginBottom': '15px',
                    'fontSize': '18px'
                }),
                dcc.Markdown("""
                **Sistema de Ecuaciones Diferenciales:**

                $$
                \\begin{align*}
                \\frac{dS}{dt} &= -\\beta S \\frac{I}{N} \\\\
                \\frac{dI}{dt} &= \\beta S \\frac{I}{N} - \\gamma I \\\\
                \\frac{dR}{dt} &= \\gamma I
                \\end{align*}
                $$

                **Variables:**
                - **S**: Susceptibles
                - **I**: Infectados  
                - **R**: Recuperados
                - **N**: Población total (S + I + R)
                """, mathjax=True)
            ], style={
                'backgroundColor': '#f1f5f9',
                'padding': '20px',
                'borderRadius': '8px',
                'border': '1px solid #e2e8f0',
                'marginBottom': '25px'
            }),

            # Botón de simulación
            html.Button(
                "🦠 Ejecutar Simulación Epidemiológica",
                id='btn-simular',
                n_clicks=0,
                style={
                    'width': '100%',
                    'backgroundColor': '#dc2626',
                    'color': 'white',
                    'padding': '15px 20px',
                    'border': 'none',
                    'borderRadius': '10px',
                    'fontSize': '18px',
                    'fontWeight': '600',
                    'cursor': 'pointer',
                    'transition': 'all 0.3s ease',
                    'boxShadow': '0 4px 6px rgba(220, 38, 38, 0.3)'
                }
            )

        ], style={
            'width': '38%',
            'padding': '30px',
            'border': '2px solid #e2e8f0',
            'borderRadius': '12px',
            'backgroundColor': '#ffffff',
            'boxShadow': '0 4px 6px rgba(0, 0, 0, 0.05)'
        }),

        # === PANEL DE VISUALIZACIÓN ===
        html.Div([
            html.H2("Dinámica de la Epidemia", style={
                'textAlign': 'center',
                'color': '#334155',
                'marginBottom': '20px',
                'borderBottom': '2px solid #e2e8f0',
                'paddingBottom': '10px'
            }),
            
            dcc.Graph(
                id='sir-graph',
                style={
                    'height': '75vh',
                    'width': '100%',
                    'border': '2px solid #e2e8f0',
                    'borderRadius': '12px',
                    'backgroundColor': 'white',
                    'padding': '10px'
                }
            ),
            
            # Panel de métricas
            html.Div(id='sir-metrics', style={
                'marginTop': '20px',
                'padding': '20px',
                'backgroundColor': '#fef2f2',
                'border': '1px solid #fecaca',
                'borderRadius': '8px'
            })
        ], style={'width': '58%'}),
    ])
])


# === CALLBACK PRINCIPAL ===
@dash.callback(
    [Output('sir-graph', 'figure'),
     Output('sir-metrics', 'children')],
    [Input('btn-simular', 'n_clicks'),
     Input('input-N', 'value'),
     Input('input-beta', 'value'),
     Input('input-gamma', 'value'),
     Input('input-I0', 'value'),
     Input('input-tmax', 'value')]
)
def simular_epidemia(n_clicks, N, beta, gamma, I0, tmax):
    ctx = callback_context
    triggered = ctx.triggered[0]['prop_id'] if ctx.triggered else ''

    # Estado inicial - mostrar instrucciones
    if 'btn-simular' not in triggered or n_clicks == 0:
        fig = go.Figure()
        fig.update_layout(
            title="<b>Simulador Epidemiológico SIR</b><br><sub>Configura los parámetros y ejecuta la simulación</sub>",
            xaxis_title="Tiempo (días)",
            yaxis_title="Número de Individuos",
            template="plotly_white",
            margin=dict(l=60, r=40, t=80, b=60),
            annotations=[dict(
                text="🎛️ Configura los parámetros epidemiológicos y presiona 'Ejecutar Simulación'",
                xref="paper", yref="paper",
                x=0.5, y=0.5, showarrow=False,
                font=dict(size=16, color="#64748b"),
                bgcolor="rgba(255,255,255,0.9)",
                bordercolor="#e2e8f0",
                borderwidth=1,
                borderpad=10
            )]
        )
        return fig, html.Div("⏳ Esperando configuración inicial...", style={'color': '#64748b'})

    # Validar y convertir parámetros
    try:
        N = float(N)
        beta = float(beta)
        gamma = float(gamma)
        I0 = float(I0)
        tmax = int(tmax)
        
        if I0 >= N:
            raise ValueError("Los infectados iniciales no pueden ser mayores que la población total")
            
    except (TypeError, ValueError) as e:
        error_fig = go.Figure()
        error_fig.update_layout(
            title="<b>Error en los Parámetros</b>",
            annotations=[dict(
                text="Verifica que todos los valores sean numéricos válidos",
                x=0.5, y=0.5, showarrow=False,
                font=dict(size=14, color="red")
            )]
        )
        return error_fig, html.Div("❌ Error: Verifica los valores ingresados", style={'color': '#dc2626'})

    # === SIMULACIÓN NUMÉRICA DEL MODELO SIR ===
    S0 = N - I0
    R0 = 0
    dt = 0.1
    t = np.arange(0, tmax, dt)

    # Arrays para almacenar resultados
    S, I, R = [S0], [I0], [R0]

    # Integración numérica (método de Euler)
    for _ in t[1:]:
        dS = -beta * S[-1] * I[-1] / N
        dI = beta * S[-1] * I[-1] / N - gamma * I[-1]
        dR = gamma * I[-1]

        S.append(S[-1] + dS * dt)
        I.append(I[-1] + dI * dt)
        R.append(R[-1] + dR * dt)

    # === CONSTRUCCIÓN DEL GRÁFICO ===
    fig = go.Figure()
    
    # Susceptibles
    fig.add_trace(go.Scatter(
        x=t, y=S, mode='lines', name='Susceptibles (S)',
        line=dict(color='#3b82f6', width=3),
        hovertemplate='<b>Día</b>: %{x:.1f}<br><b>Susceptibles</b>: %{y:.0f}<extra></extra>',
        fill='tozeroy', fillcolor='rgba(59, 130, 246, 0.1)'
    ))
    
    # Infectados
    fig.add_trace(go.Scatter(
        x=t, y=I, mode='lines', name='Infectados (I)',
        line=dict(color='#ef4444', width=3),
        hovertemplate='<b>Día</b>: %{x:.1f}<br><b>Infectados</b>: %{y:.0f}<extra></extra>',
        fill='tozeroy', fillcolor='rgba(239, 68, 68, 0.1)'
    ))
    
    # Recuperados
    fig.add_trace(go.Scatter(
        x=t, y=R, mode='lines', name='Recuperados (R)',
        line=dict(color='#10b981', width=3),
        hovertemplate='<b>Día</b>: %{x:.1f}<br><b>Recuperados</b>: %{y:.0f}<extra></extra>',
        fill='tozeroy', fillcolor='rgba(16, 185, 129, 0.1)'
    ))

    fig.update_layout(
        title="<b>Evolución Temporal del Modelo SIR</b>",
        xaxis_title="Tiempo (días)",
        yaxis_title="Número de Individuos",
        template="plotly_white",
        margin=dict(l=60, r=40, t=80, b=60),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            bgcolor='rgba(255,255,255,0.9)'
        ),
        hovermode='x unified',
        font=dict(family="Segoe UI, sans-serif", size=14)
    )

    # === CÁLCULO DE MÉTRICAS EPIDEMIOLÓGICAS ===
    max_infectados = max(I)
    pico_epidemico = t[np.argmax(I)]
    total_recuperados = R[-1]
    tasa_ataque = (total_recuperados / N) * 100
    numero_reproduccion = beta / gamma

    metrics = html.Div([
        html.H3("📈 Métricas Epidemiológicas", style={
            'color': '#7c2d12',
            'marginBottom': '15px'
        }),
        html.Div(style={'display': 'grid', 'gridTemplateColumns': '1fr 1fr', 'gap': '15px'}, children=[
            html.Div([
                html.Strong("Número Básico de Reproducción (R₀):"),
                html.P(f"{numero_reproduccion:.2f}", style={'margin': '5px 0', 'fontSize': '18px', 'color': '#dc2626'})
            ]),
            html.Div([
                html.Strong("Pico de Infectados:"),
                html.P(f"{max_infectados:.0f} personas", style={'margin': '5px 0', 'fontSize': '18px'})
            ]),
            html.Div([
                html.Strong("Día del Pico Epidemiológico:"),
                html.P(f"Día {pico_epidemico:.1f}", style={'margin': '5px 0', 'fontSize': '18px'})
            ]),
            html.Div([
                html.Strong("Tasa de Ataque Final:"),
                html.P(f"{tasa_ataque:.1f}%", style={'margin': '5px 0', 'fontSize': '18px'})
            ])
        ])
    ])

    return fig, metrics