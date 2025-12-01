import dash
from dash import dcc, html, Input, Output, callback_context
import numpy as np
import plotly.graph_objects as go

# Registrar esta página
dash.register_page(__name__, path='/campo_vectorial', name="Visualizador de Campos Vectoriales", order=5)

# === LAYOUT ===
layout = html.Div(style={
    'fontFamily': 'Segoe UI, system-ui, sans-serif',
    'backgroundColor': '#f8fafc',
    'padding': '30px',
    'minHeight': '100vh'
}, children=[

    html.H1("Visualizador Interactivo de Campos Vectoriales", style={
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

        # === PANEL DE CONFIGURACIÓN ===
        html.Div([
            html.H2("Configuración del Campo Vectorial", style={
                'textAlign': 'center',
                'marginBottom': '25px',
                'color': '#334155',
                'borderBottom': '2px solid #e2e8f0',
                'paddingBottom': '10px'
            }),

            # Componente X
            html.Div([
                html.Label("Componente Horizontal (dx/dt)", style={
                    'fontWeight': '600',
                    'color': '#475569',
                    'marginBottom': '8px',
                    'display': 'block'
                }),
                dcc.Input(
                    id='input-fx',
                    type='text',
                    value='Y*(X**2+Y**2)',
                    style={
                        'width': '100%',
                        'padding': '12px',
                        'border': '2px solid #e2e8f0',
                        'borderRadius': '8px',
                        'fontSize': '16px',
                        'marginBottom': '5px',
                        'fontFamily': 'monospace'
                    }
                ),
                html.Small("Función que define la velocidad en dirección X", style={
                    'color': '#64748b',
                    'fontSize': '12px'
                })
            ], style={'marginBottom': '20px'}),

            # Componente Y
            html.Div([
                html.Label("Componente Vertical (dy/dt)", style={
                    'fontWeight': '600',
                    'color': '#475569',
                    'marginBottom': '8px',
                    'display': 'block'
                }),
                dcc.Input(
                    id='input-fy',
                    type='text',
                    value='-(X**2+Y**2)*Y',
                    style={
                        'width': '100%',
                        'padding': '12px',
                        'border': '2px solid #e2e8f0',
                        'borderRadius': '8px',
                        'fontSize': '16px',
                        'marginBottom': '5px',
                        'fontFamily': 'monospace'
                    }
                ),
                html.Small("Función que define la velocidad en dirección Y", style={
                    'color': '#64748b',
                    'fontSize': '12px'
                })
            ], style={'marginBottom': '20px'}),

            # Parámetros de visualización
            html.Div([
                html.H3("Parámetros de Visualización", style={
                    'color': '#334155',
                    'marginBottom': '15px',
                    'fontSize': '18px'
                }),
                
                html.Div([
                    html.Label("Rango del Dominio en X", style={
                        'fontWeight': '600',
                        'color': '#475569',
                        'marginBottom': '8px',
                        'display': 'block'
                    }),
                    dcc.Input(
                        id='input-xrange',
                        type='number',
                        value=5,
                        min=1,
                        max=20,
                        style={
                            'width': '100%',
                            'padding': '12px',
                            'border': '2px solid #e2e8f0',
                            'borderRadius': '8px',
                            'fontSize': '16px',
                            'marginBottom': '5px'
                        }
                    ),
                    html.Small("Extensión del dominio en el eje horizontal", style={
                        'color': '#64748b',
                        'fontSize': '12px'
                    })
                ], style={'marginBottom': '15px'}),

                html.Div([
                    html.Label("Rango del Dominio en Y", style={
                        'fontWeight': '600',
                        'color': '#475569',
                        'marginBottom': '8px',
                        'display': 'block'
                    }),
                    dcc.Input(
                        id='input-yrange',
                        type='number',
                        value=5,
                        min=1,
                        max=20,
                        style={
                            'width': '100%',
                            'padding': '12px',
                            'border': '2px solid #e2e8f0',
                            'borderRadius': '8px',
                            'fontSize': '16px',
                            'marginBottom': '5px'
                        }
                    ),
                    html.Small("Extensión del dominio en el eje vertical", style={
                        'color': '#64748b',
                        'fontSize': '12px'
                    })
                ], style={'marginBottom': '15px'}),

                html.Div([
                    html.Label("Resolución de la Malla", style={
                        'fontWeight': '600',
                        'color': '#475569',
                        'marginBottom': '8px',
                        'display': 'block'
                    }),
                    dcc.Input(
                        id='input-grid',
                        type='number',
                        value=15,
                        min=5,
                        max=50,
                        style={
                            'width': '100%',
                            'padding': '12px',
                            'border': '2px solid #e2e8f0',
                            'borderRadius': '8px',
                            'fontSize': '16px',
                            'marginBottom': '5px'
                        }
                    ),
                    html.Small("Número de puntos en cada dirección de la malla", style={
                        'color': '#64748b',
                        'fontSize': '12px'
                    })
                ], style={'marginBottom': '15px'})
            ], style={'marginBottom': '25px'}),

            # Botón de generación
            html.Button(
                "🔄 Generar Campo Vectorial",
                id='btn-generar',
                n_clicks=0,
                style={
                    'width': '100%',
                    'backgroundColor': '#3b82f6',
                    'color': 'white',
                    'padding': '15px 20px',
                    'border': 'none',
                    'borderRadius': '10px',
                    'fontSize': '18px',
                    'fontWeight': '600',
                    'cursor': 'pointer',
                    'transition': 'all 0.3s ease',
                    'boxShadow': '0 4px 6px rgba(59, 130, 246, 0.3)'
                }
            ),

            # Panel de ejemplos
            html.Div([
                html.H3("📚 Ejemplos para Explorar", style={
                    'color': '#334155',
                    'marginBottom': '15px',
                    'marginTop': '30px'
                }),
                html.Div([
                    html.P("• Flujo radial: dx/dt = X, dy/dt = Y", style={
                        'margin': '8px 0', 'fontFamily': 'monospace', 'fontSize': '14px'
                    }),
                    html.P("• Campo rotacional: dx/dt = -Y, dy/dt = X", style={
                        'margin': '8px 0', 'fontFamily': 'monospace', 'fontSize': '14px'
                    }),
                    html.P("• Sistema no lineal: dx/dt = X*Y, dy/dt = np.cos(Y)", style={
                        'margin': '8px 0', 'fontFamily': 'monospace', 'fontSize': '14px'
                    }),
                    html.P("• Sumidero: dx/dt = -X, dy/dt = -Y", style={
                        'margin': '8px 0', 'fontFamily': 'monospace', 'fontSize': '14px'
                    })
                ], style={
                    'backgroundColor': '#f1f5f9',
                    'padding': '15px',
                    'borderRadius': '8px',
                    'border': '1px solid #e2e8f0'
                })
            ])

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
            html.H2("Representación Gráfica del Campo", style={
                'textAlign': 'center',
                'color': '#334155',
                'marginBottom': '20px',
                'borderBottom': '2px solid #e2e8f0',
                'paddingBottom': '10px'
            }),
            
            dcc.Graph(
                id='vector-field-graph',
                style={
                    'height': '75vh',
                    'width': '100%',
                    'border': '2px solid #e2e8f0',
                    'borderRadius': '12px',
                    'backgroundColor': 'white',
                    'padding': '10px'
                }
            ),
            
            # Panel de información
            html.Div(id='field-info', style={
                'marginTop': '20px',
                'padding': '15px',
                'backgroundColor': '#f0f9ff',
                'border': '1px solid #bae6fd',
                'borderRadius': '8px',
                'fontSize': '14px'
            })
        ], style={'width': '58%'}),
    ])
])


# === CALLBACK PRINCIPAL ===
@dash.callback(
    [Output('vector-field-graph', 'figure'),
     Output('field-info', 'children')],
    [Input('btn-generar', 'n_clicks'),
     Input('input-fx', 'value'),
     Input('input-fy', 'value'),
     Input('input-xrange', 'value'),
     Input('input-yrange', 'value'),
     Input('input-grid', 'value')]
)
def generar_campo_vectorial(n_clicks, fx_str, fy_str, xrange_val, yrange_val, grid_size):
    ctx = callback_context
    triggered = ctx.triggered[0]['prop_id'] if ctx.triggered else ''

    # Estado inicial - mostrar instrucciones
    if 'btn-generar' not in triggered or n_clicks == 0:
        fig = go.Figure()
        fig.update_layout(
            title="<b>Visualizador de Campos Vectoriales</b><br><sub>Configura las funciones y genera la visualización</sub>",
            xaxis_title="Coordenada x",
            yaxis_title="Coordenada y",
            template="plotly_white",
            margin=dict(l=60, r=40, t=80, b=60),
            annotations=[dict(
                text="🎛️ Define las componentes del campo vectorial y presiona 'Generar Campo Vectorial'",
                xref="paper", yref="paper",
                x=0.5, y=0.5, showarrow=False,
                font=dict(size=16, color="#64748b"),
                bgcolor="rgba(255,255,255,0.9)",
                bordercolor="#e2e8f0",
                borderwidth=1,
                borderpad=10
            )]
        )
        return fig, html.Div("⏳ Esperando configuración del campo vectorial...", style={'color': '#64748b'})

    # Validar parámetros numéricos
    try:
        xrange_val = float(xrange_val)
        yrange_val = float(yrange_val)
        grid_size = int(grid_size)
    except (TypeError, ValueError):
        error_fig = go.Figure()
        error_fig.update_layout(
            title="<b>Error en los Parámetros</b>",
            annotations=[dict(
                text="Verifica que los rangos y resolución sean valores numéricos válidos",
                x=0.5, y=0.5, showarrow=False,
                font=dict(size=14, color="red")
            )]
        )
        return error_fig, html.Div("❌ Error: Verifica los valores numéricos ingresados", style={'color': '#dc2626'})

    # Crear malla de puntos
    x = np.linspace(-xrange_val, xrange_val, grid_size)
    y = np.linspace(-yrange_val, yrange_val, grid_size)
    X, Y = np.meshgrid(x, y)

    # Evaluar las funciones del campo vectorial
    try:
        local_vars = {'X': X, 'Y': Y, 'np': np}
        U = eval(fx_str, {}, local_vars)
        V = eval(fy_str, {}, local_vars)
    except Exception as e:
        error_fig = go.Figure()
        error_fig.update_layout(
            title="<b>Error en la Evaluación</b>",
            annotations=[dict(
                text=f"Error al evaluar las ecuaciones: {str(e)}",
                x=0.5, y=0.5, showarrow=False,
                font=dict(size=14, color="red")
            )]
        )
        return error_fig, html.Div(f"❌ Error de sintaxis: {str(e)}", style={'color': '#dc2626'})

    # Calcular magnitud y normalizar vectores
    magnitud = np.sqrt(U**2 + V**2)
    magnitud[magnitud == 0] = 1e-9  # Evitar división por cero
    U_normalizado, V_normalizado = U / magnitud, V / magnitud

    # Crear visualización del campo vectorial
    fig = go.Figure()
    
    # Agregar vectores normalizados
    for i in range(grid_size):
        for j in range(grid_size):
            # Usar color basado en la magnitud
            color_intensity = min(1.0, magnitud[i, j] / (magnitud.max() + 1e-9))
            color = f'rgb({int(59 * color_intensity)}, {int(130 * color_intensity)}, {int(246 * color_intensity)})'
            
            fig.add_trace(go.Scatter(
                x=[X[i, j], X[i, j] + 0.4 * U_normalizado[i, j]],
                y=[Y[i, j], Y[i, j] + 0.4 * V_normalizado[i, j]],
                mode='lines',
                line=dict(color=color, width=2 + color_intensity * 2),
                showlegend=False,
                hoverinfo='skip'
            ))

    # Configurar el layout del gráfico
    fig.update_layout(
        title=f"<b>Campo Vectorial:</b> dx/dt = {fx_str}, dy/dt = {fy_str}",
        xaxis_title="Coordenada x",
        yaxis_title="Coordenada y",
        template="plotly_white",
        margin=dict(l=60, r=40, t=80, b=60),
        xaxis=dict(scaleanchor="y", scaleratio=1, constrain='domain'),
        yaxis=dict(constrain='domain'),
        showlegend=False,
        font=dict(family="Segoe UI, sans-serif", size=14)
    )

    # Información del campo
    info_content = html.Div([
        html.H4("📊 Características del Campo", style={'marginBottom': '10px', 'color': '#0369a1'}),
        html.Div(style={'display': 'grid', 'gridTemplateColumns': '1fr 1fr', 'gap': '10px'}, children=[
            html.Div([
                html.Strong("Magnitud mínima:"),
                html.P(f"{magnitud.min():.4f}", style={'margin': '5px 0'})
            ]),
            html.Div([
                html.Strong("Magnitud máxima:"),
                html.P(f"{magnitud.max():.4f}", style={'margin': '5px 0'})
            ]),
            html.Div([
                html.Strong("Resolución de malla:"),
                html.P(f"{grid_size} × {grid_size}", style={'margin': '5px 0'})
            ]),
            html.Div([
                html.Strong("Dominio:"),
                html.P(f"X: ±{xrange_val}, Y: ±{yrange_val}", style={'margin': '5px 0'})
            ])
        ])
    ])

    return fig, info_content