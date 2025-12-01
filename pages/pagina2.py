import dash
from dash import dcc, html
import numpy as np

dash.register_page(__name__, path='/pagina2', name="Modelo Logístico", order=2)

# === Parámetros del Modelo Logístico ===
P0 = 100     # Población inicial
r = 0.03     # Tasa de crecimiento intrínseco
K = 1000     # Capacidad de carga del entorno
t = np.linspace(0, 100, 200)
# Solución de la ecuación logística
P = K / (1 + ((K - P0) / P0) * np.exp(-r * t))

layout = html.Div(style={
    'display': 'flex',
    'height': 'calc(100vh - 60px)',
    'margin': '0',
    'padding': '0',
    'fontFamily': 'Segoe UI, system-ui, sans-serif',
    'fontSize': '15px',
    'color': '#2d3748',
    'backgroundColor': '#f7fafc',
    'lineHeight': '1.6'
}, children=[

    # === Panel de Contenido Teórico ===
    html.Div(style={
        'width': '50%',
        'padding': '35px',
        'overflowY': 'auto',
        'backgroundColor': '#ffffff',
        'borderRight': '2px solid #e2e8f0',
        'boxSizing': 'border-box',
        'boxShadow': '2px 0 8px rgba(0,0,0,0.05)'
    }, children=[

        html.H1("Dinámica Poblacional con Recursos Limitados", style={
            'color': '#2d3748',
            'marginBottom': '25px',
            'fontWeight': '700',
            'fontSize': '28px',
            'borderBottom': '3px solid #4299e1',
            'paddingBottom': '10px'
        }),

        dcc.Markdown("""
El **modelo logístico** representa la evolución de una población en un entorno con restricciones ambientales. 
A diferencia del crecimiento exponencial ilimitado, este enfoque incorpora el concepto de **capacidad de carga ambiental** \(K\), 
que define el límite máximo de individuos que el ecosistema puede sustentar de manera permanente.

### Fundamentos Matemáticos

La formulación diferencial que gobierna este comportamiento es:

$$
\\frac{dP}{dt} = rP\\left(1 - \\frac{P}{K}\\right)
$$

Esta ecuación captura dos fenómenos fundamentales:
- **Crecimiento potencial** \(rP\): Expansión poblacional sin restricciones
- **Regulación denso-dependiente** \(1 - P/K\): Factor que reduce el crecimiento conforme la población se aproxima a \(K\)

### Solución Analítica

La expresión cerrada que describe la trayectoria temporal es:

$$
P(t) = \\frac{K}{1 + \\left(\\frac{K - P_0}{P_0}\\right)e^{-rt}}
$$

### Configuración del Ejemplo

- **Población inicial** \(P_0 = 100\): Número de individuos al inicio del estudio
- **Tasa intrínseca de crecimiento** \(r = 0.03\): Potencial reproductivo por unidad temporal  
- **Capacidad de carga** \(K = 1000\): Límite máximo sostenible del hábitat

La simulación muestra cómo la población converge asintóticamente hacia el valor \(K\) a medida que transcurre el tiempo.
        """, mathjax=True, style={'lineHeight': '1.7'})
    ]),

    # === Panel de Visualización ===
    html.Div(style={
        'width': '50%',
        'padding': '25px',
        'backgroundColor': '#ffffff',
        'boxSizing': 'border-box',
        'display': 'flex',
        'flexDirection': 'column',
        'justifyContent': 'center',
        'alignItems': 'center',
        'borderLeft': '2px solid #e2e8f0',
        'boxShadow': '-2px 0 8px rgba(0,0,0,0.05)'
    }, children=[

        html.Div(style={
            'width': '100%',
            'height': '100%',
            'border': '2px solid #e2e8f0',
            'borderRadius': '12px',
            'overflow': 'hidden',
            'backgroundColor': '#fafafa',
            'boxShadow': '0 4px 6px rgba(0, 0, 0, 0.1)'
        }, children=[
            dcc.Graph(
                id='logistic-dynamics-plot',
                figure={
                    'data': [{
                        'x': t,
                        'y': P,
                        'type': 'scatter',
                        'mode': 'lines',
                        'line': {
                            'color': '#3182ce',
                            'width': 4,
                            'shape': 'spline'
                        },
                        'fill': 'tozeroy',
                        'fillcolor': 'rgba(49, 130, 206, 0.1)',
                        'name': 'Población P(t)',
                        'hovertemplate': '<b>Tiempo</b>: %{x:.1f} u.t.<br><b>Población</b>: %{y:.1f} ind.<br><extra></extra>'
                    }, {
                        'x': [0, 100],
                        'y': [K, K],
                        'type': 'scatter',
                        'mode': 'lines',
                        'line': {
                            'color': '#e53e3e',
                            'width': 2,
                            'dash': 'dash'
                        },
                        'name': f'Capacidad de carga (K={K})',
                        'hovertemplate': '<b>Límite ambiental</b>: %{y} individuos<extra></extra>'
                    }],
                    'layout': {
                        'title': {
                            'text': '<b>Trayectoria del Crecimiento Logístico</b>',
                            'font': {
                                'size': 22,
                                'color': '#2d3748',
                                'family': 'Segoe UI'
                            },
                            'x': 0.5,
                            'y': 0.95
                        },
                        'xaxis': {
                            'title': {
                                'text': 'Tiempo (unidades)',
                                'font': {'size': 14, 'color': '#4a5568'}
                            },
                            'gridcolor': '#edf2f7',
                            'zerolinecolor': '#cbd5e0',
                            'showline': True,
                            'linewidth': 1,
                            'linecolor': '#cbd5e0',
                            'mirror': True
                        },
                        'yaxis': {
                            'title': {
                                'text': 'Tamaño Poblacional P(t)',
                                'font': {'size': 14, 'color': '#4a5568'}
                            },
                            'gridcolor': '#edf2f7',
                            'zerolinecolor': '#cbd5e0',
                            'showline': True,
                            'linewidth': 1,
                            'linecolor': '#cbd5e0',
                            'mirror': True,
                            'range': [0, 1200]
                        },
                        'margin': {'l': 70, 'r': 40, 't': 80, 'b': 70},
                        'paper_bgcolor': 'rgba(255,255,255,1)',
                        'plot_bgcolor': '#ffffff',
                        'font': {
                            'family': 'Segoe UI, sans-serif',
                            'size': 13,
                            'color': '#4a5568'
                        },
                        'legend': {
                            'orientation': 'h',
                            'yanchor': 'bottom',
                            'y': 1.02,
                            'xanchor': 'right',
                            'x': 1,
                            'bgcolor': 'rgba(255,255,255,0.9)',
                            'bordercolor': '#e2e8f0',
                            'borderwidth': 1,
                            'font': {'size': 12}
                        },
                        'hoverlabel': {
                            'bgcolor': '#2d3748',
                            'font_size': 12,
                            'font_family': 'Segoe UI'
                        }
                    }
                },
                config={
                    'displayModeBar': True,
                    'scrollZoom': True,
                    'displaylogo': False,
                    'modeBarButtonsToRemove': ['pan2d', 'lasso2d']
                }
            )
        ]),
        
        # Panel informativo adicional
        html.Div(style={
            'marginTop': '20px',
            'padding': '15px 20px',
            'backgroundColor': '#ebf8ff',
            'border': '1px solid #bee3f8',
            'borderRadius': '8px',
            'width': '100%'
        }, children=[
            html.H4("📊 Características del Modelo", style={
                'margin': '0 0 10px 0',
                'color': '#2b6cb0',
                'fontSize': '16px'
            }),
            html.Ul([
                html.Li("Fase inicial de crecimiento exponencial", style={'marginBottom': '5px'}),
                html.Li("Punto de inflexión en la curva (máxima tasa de crecimiento)", style={'marginBottom': '5px'}),
                html.Li("Convergencia asintótica hacia la capacidad de carga K", style={'marginBottom': '5px'})
            ], style={'margin': '0', 'paddingLeft': '20px', 'color': '#4a5568'})
        ])
    ])
])