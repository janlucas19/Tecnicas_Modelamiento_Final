import dash
from dash import html, dcc, Input, Output, State, callback
import requests
import plotly.graph_objects as go
import pandas as pd

dash.register_page(__name__, path="/poblacion-mundial", name="Población Mundial", order=5)

# =====================================================
# COLORES POR REGIÓN
# =====================================================

REGION_COLORS = {
    "Asia": "#FF6B6B",
    "Africa": "#4D96FF", 
    "Europe": "#4CD964",
    "North America": "#FFD93D",
    "South America": "#FF9F45",
    "Oceania": "#9B59B6",
    "World": "#00D4FF"
}

# =====================================================
# FUNCIONES API POBLACIÓN MUNDIAL
# =====================================================

def obtener_lista_paises():
    """Obtener lista de países disponibles"""
    try:
        url = "https://restcountries.com/v3.1/all?fields=name,population,region"
        response = requests.get(url, timeout=10)
        data = response.json()
        
        paises = []
        for country in data:
            nombre = country.get('name', {}).get('common', 'Desconocido')
            region = country.get('region', 'Desconocida')
            poblacion = country.get('population', 0)
            
            paises.append({
                "nombre": nombre,
                "region": region,
                "poblacion": poblacion
            })
        
        # Ordenar por población descendente
        paises.sort(key=lambda x: x["poblacion"], reverse=True)
        return paises
        
    except Exception as e:
        print(f"Error obteniendo países: {e}")
        return []

def obtener_datos_pais(nombre_pais):
    """Obtener datos detallados de un país"""
    try:
        url = f"https://restcountries.com/v3.1/name/{nombre_pais}"
        response = requests.get(url, timeout=10)
        data = response.json()[0]  # Tomar el primer resultado
        
        info = {
            "nombre": data.get('name', {}).get('common', 'Desconocido'),
            "nombre_oficial": data.get('name', {}).get('official', 'Desconocido'),
            "poblacion": data.get('population', 0),
            "region": data.get('region', 'Desconocida'),
            "subregion": data.get('subregion', 'Desconocida'),
            "capital": data.get('capital', ['Desconocida'])[0] if data.get('capital') else 'Desconocida',
            "area": data.get('area', 0),
            "bandera": data.get('flags', {}).get('png', ''),
            "moneda": list(data.get('currencies', {}).values())[0].get('name', 'Desconocida') if data.get('currencies') else 'Desconocida',
            "idiomas": ", ".join(data.get('languages', {}).values()) if data.get('languages') else 'Desconocido'
        }
        
        return info
        
    except Exception as e:
        print(f"Error obteniendo datos del país: {e}")
        return None

def obtener_datos_poblacion_historica(pais):
    """Obtener datos históricos de población (simulados para el ejemplo)"""
    # En una implementación real, usarías una API como World Bank
    años = list(range(1960, 2024, 5))
    
    # Simular crecimiento poblacional basado en datos reales aproximados
    poblacion_base = {
        "China": 667000000,
        "India": 449000000,
        "United States": 180000000,
        "Indonesia": 97000000,
        "Brazil": 73000000,
        "Mexico": 38000000,
        "Japan": 94000000,
        "Germany": 73000000,
        "France": 46000000,
        "United Kingdom": 53000000
    }
    
    base = poblacion_base.get(pais, 10000000)
    
    poblaciones = []
    for i, año in enumerate(años):
        # Simular crecimiento
        crecimiento = base * (1.015 ** i)  # 1.5% anual aproximado
        poblaciones.append(int(crecimiento))
    
    return años, poblaciones

def calcular_tasas(poblacion_actual, poblacion_anterior):
    """Calcular tasas de natalidad y mortalidad simuladas"""
    # Tasas basadas en datos reales aproximados
    tasas_base = {
        "Africa": {"natalidad": 35, "mortalidad": 8},
        "Asia": {"natalidad": 18, "mortalidad": 7},
        "Europe": {"natalidad": 10, "mortalidad": 10},
        "North America": {"natalidad": 12, "mortalidad": 8},
        "South America": {"natalidad": 16, "mortalidad": 6},
        "Oceania": {"natalidad": 17, "mortalidad": 7}
    }
    
    return tasas_base

# =====================================================
# LAYOUT POBLACIÓN MUNDIAL
# =====================================================

layout = html.Div([

    html.Div([

        # ---------------- COLUMNA IZQUIERDA ----------------
        html.Div(
            [

                html.H1("🌍 Datos de Población Mundial", style={
                    'textAlign': 'center',
                    'color': '#1e293b',
                    'marginBottom': '20px',
                    'fontSize': '28px'
                }),

                html.Div([
                    html.Label("Buscar País", style={
                        'fontWeight': 'bold',
                        'marginBottom': '8px',
                        'display': 'block',
                        'fontSize': '16px'
                    }),
                    dcc.Dropdown(
                        id="input-pais",
                        placeholder="Escribe o elige un país...",
                        value="Peru",
                        options=[],
                        searchable=True,
                        clearable=True,
                        style={
                            'marginBottom': '15px',
                            'border': '2px solid #00D4FF',
                            'borderRadius': '8px',
                            'fontSize': '14px'
                        }
                    ),
                ]),

                html.Button("📊 Cargar Datos", id="btn-buscar", style={
                    'width': '100%',
                    'backgroundColor': '#00D4FF',
                    'color': 'white',
                    'padding': '12px',
                    'border': 'none',
                    'borderRadius': '8px',
                    'fontSize': '16px',
                    'cursor': 'pointer',
                    'marginBottom': '20px',
                    'fontWeight': 'bold',
                    'transition': 'all 0.3s ease'
                }),

                html.Div(id="mensaje-pais", style={
                    'padding': '12px',
                    'backgroundColor': '#f0f9ff',
                    'border': '1px solid #bae6fd',
                    'borderRadius': '6px',
                    'marginBottom': '20px',
                    'fontSize': '14px',
                    'textAlign': 'center'
                }),

                html.Div(id="contenedor-info-pais", style={
                    'marginBottom': '25px'
                }),

                html.Div([
                    html.H3("📈 Estadísticas Clave", style={
                        'color': '#334155',
                        'marginBottom': '15px',
                        'borderBottom': '2px solid #00D4FF',
                        'paddingBottom': '8px'
                    }),
                    html.Div(id="estadisticas-contenedor", style={
                        'display': 'grid',
                        'gap': '12px',
                        'gridTemplateColumns': '1fr 1fr'
                    })
                ])

            ],
            style={
                'width': '35%',
                'padding': '25px',
                'backgroundColor': 'white',
                'borderRadius': '12px',
                'boxShadow': '0 8px 25px rgba(0,0,0,0.1)',
                'border': '1px solid #e0f7ff'
            }
        ),

        # ---------------- COLUMNA DERECHA ----------------
        html.Div(
            [
                html.Div([
                    html.Img(id="bandera-pais", style={
                        'width': '100%',
                        'maxWidth': '300px',
                        'height': 'auto',
                        'borderRadius': '12px',
                        'boxShadow': '0 8px 16px rgba(0,0,0,0.1)',
                        'border': '2px solid #e2e8f0'
                    })
                ], style={'textAlign': 'center', 'marginBottom': '25px'}),

                html.Div([
                    html.H4("🌡️ Tasas Demográficas", style={
                        'textAlign': 'center',
                        'marginBottom': '15px',
                        'color': '#475569'
                    }),
                    html.Div(id="tasas-demograficas", style={
                        'padding': '20px',
                        'backgroundColor': '#f8fafc',
                        'borderRadius': '8px',
                        'border': '1px solid #e2e8f0',
                        'fontSize': '14px',
                        'lineHeight': '1.5'
                    })
                ], style={'marginBottom': '25px'}),

                html.Div([
                    dcc.Graph(id="grafico-poblacion-historia")
                ], style={
                    'border': '2px solid #e2e8f0',
                    'borderRadius': '12px',
                    'padding': '20px',
                    'backgroundColor': 'white',
                    'marginBottom': '25px'
                }),

                html.Div([
                    dcc.Graph(id="grafico-tasas-comparacion")
                ], style={
                    'border': '2px solid #e2e8f0',
                    'borderRadius': '12px',
                    'padding': '20px',
                    'backgroundColor': 'white'
                })

            ],
            style={
                'width': '62%',
                'padding': '25px'
            }
        )

    ], style={
        'display': 'flex',
        'gap': '30px',
        'width': '100%',
        'maxWidth': '1400px',
        'margin': '0 auto'
    })

], style={
    'padding': '30px',
    'backgroundColor': '#f8fafc',
    'minHeight': '100vh',
    'fontFamily': 'Segoe UI, sans-serif',
    'background': 'linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%)'
})


# =====================================================
# CALLBACK: CARGAR LISTA DE PAÍSES EN EL DROPDOWN
# =====================================================

@callback(
    Output("input-pais", "options"),
    Input("input-pais", "search_value"),
    prevent_initial_call=False
)
def cargar_dropdown_paises(search):
    paises = obtener_lista_paises()
    
    return [
        {
            "label": f"{pais['nombre']} ({pais['poblacion']:,})", 
            "value": pais['nombre']
        }
        for pais in paises[:100]  # Mostrar solo los 100 más poblados
    ]


# =====================================================
# CALLBACK PRINCIPAL
# =====================================================

@callback(
    Output("bandera-pais", "src"),
    Output("contenedor-info-pais", "children"),
    Output("estadisticas-contenedor", "children"),
    Output("tasas-demograficas", "children"),
    Output("grafico-poblacion-historia", "figure"),
    Output("grafico-tasas-comparacion", "figure"),
    Output("mensaje-pais", "children"),
    Input("btn-buscar", "n_clicks"),
    State("input-pais", "value"),
    prevent_initial_call=False
)
def actualizar_pais(n_clicks, nombre_pais):
    if not nombre_pais:
        fig_vacio = go.Figure()
        fig_vacio.update_layout(
            title="Selecciona un país",
            annotations=[dict(
                text="Por favor selecciona un país para ver los datos",
                x=0.5, y=0.5, showarrow=False,
                font=dict(size=16, color="gray")
            )]
        )
        return "", "", "", "", fig_vacio, fig_vacio, "Selecciona un país"

    data = obtener_datos_pais(nombre_pais)

    if not data:
        fig_error = go.Figure()
        fig_error.update_layout(
            title="País no encontrado",
            annotations=[dict(
                text="No se encontraron datos para el país solicitado",
                x=0.5, y=0.5, showarrow=False,
                font=dict(size=16, color="red")
            )]
        )
        return "", "", "", "", fig_error, fig_error, "❌ País no encontrado"

    bandera = data.get("bandera", "")
    region = data.get("region", "Desconocida")
    color_region = REGION_COLORS.get(region, "#CFCFCF")

    # -------- INFORMACIÓN BÁSICA DEL PAÍS --------
    info_cards = [
        html.Div([
            html.H4("🏛️ Información del País", style={
                'marginBottom': '15px', 
                'color': '#334155',
                'borderBottom': '2px solid #00D4FF',
                'paddingBottom': '8px'
            }),
            
            html.Div([
                html.Strong("Nombre oficial: "),
                data.get('nombre_oficial', 'Desconocido')
            ], style={'marginBottom': '10px', 'fontSize': '14px'}),
            
            html.Div([
                html.Strong("Región: "),
                data.get('region', 'Desconocida')
            ], style={'marginBottom': '10px', 'fontSize': '14px'}),
            
            html.Div([
                html.Strong("Subregión: "),
                data.get('subregion', 'Desconocida')
            ], style={'marginBottom': '10px', 'fontSize': '14px'}),
            
            html.Div([
                html.Strong("Capital: "),
                data.get('capital', 'Desconocida')
            ], style={'marginBottom': '10px', 'fontSize': '14px'}),
            
            html.Div([
                html.Strong("Moneda: "),
                data.get('moneda', 'Desconocida')
            ], style={'marginBottom': '10px', 'fontSize': '14px'}),
            
            html.Div([
                html.Strong("Idiomas: "),
                data.get('idiomas', 'Desconocido')
            ], style={'fontSize': '14px'})
        ], style={
            'backgroundColor': '#f8fafc',
            'padding': '20px',
            'borderRadius': '8px',
            'border': '1px solid #e2e8f0'
        })
    ]

    # -------- ESTADÍSTICAS PRINCIPALES --------
    poblacion = data.get('poblacion', 0)
    area = data.get('area', 1)  # Evitar división por cero
    densidad = poblacion / area if area > 0 else 0
    
    estadisticas = [
        # Población
        html.Div([
            html.Div("👥", style={'fontSize': '24px', 'marginBottom': '8px'}),
            html.Strong("Población", style={'display': 'block', 'marginBottom': '5px'}),
            html.Div(f"{poblacion:,}", style={
                'fontSize': '18px', 
                'fontWeight': 'bold', 
                'color': '#00D4FF'
            })
        ], style={
            'backgroundColor': 'white',
            'padding': '15px',
            'borderRadius': '8px',
            'border': '2px solid #e2e8f0',
            'textAlign': 'center'
        }),
        
        # Área
        html.Div([
            html.Div("🗺️", style={'fontSize': '24px', 'marginBottom': '8px'}),
            html.Strong("Área (km²)", style={'display': 'block', 'marginBottom': '5px'}),
            html.Div(f"{area:,.0f}", style={
                'fontSize': '18px', 
                'fontWeight': 'bold', 
                'color': '#00D4FF'
            })
        ], style={
            'backgroundColor': 'white',
            'padding': '15px',
            'borderRadius': '8px',
            'border': '2px solid #e2e8f0',
            'textAlign': 'center'
        }),
        
        # Densidad
        html.Div([
            html.Div("🏙️", style={'fontSize': '24px', 'marginBottom': '8px'}),
            html.Strong("Densidad", style={'display': 'block', 'marginBottom': '5px'}),
            html.Div(f"{densidad:,.1f}/km²", style={
                'fontSize': '18px', 
                'fontWeight': 'bold', 
                'color': '#00D4FF'
            })
        ], style={
            'backgroundColor': 'white',
            'padding': '15px',
            'borderRadius': '8px',
            'border': '2px solid #e2e8f0',
            'textAlign': 'center'
        }),
        
        # Región
        html.Div([
            html.Div("🌎", style={'fontSize': '24px', 'marginBottom': '8px'}),
            html.Strong("Región", style={'display': 'block', 'marginBottom': '5px'}),
            html.Div(region, style={
                'fontSize': '16px', 
                'fontWeight': 'bold', 
                'color': color_region
            })
        ], style={
            'backgroundColor': 'white',
            'padding': '15px',
            'borderRadius': '8px',
            'border': '2px solid #e2e8f0',
            'textAlign': 'center'
        })
    ]

    # -------- TASAS DEMOGRÁFICAS SIMULADAS --------
    tasas = calcular_tasas(poblacion, 0)
    tasa_region = tasas.get(region, {"natalidad": 15, "mortalidad": 8})
    
    tasas_demograficas = html.Div([
        html.H4("📊 Tasas por 1000 habitantes", style={
            'marginBottom': '15px',
            'textAlign': 'center'
        }),
        
        html.Div([
            html.Div([
                html.Div("", style={
                    'width': '100%',
                    'height': '8px',
                    'backgroundColor': '#e2e8f0',
                    'borderRadius': '4px',
                    'marginBottom': '5px'
                }),
                html.Div("", style={
                    'width': f"{min(tasa_region['natalidad'] * 2, 100)}%",
                    'height': '8px',
                    'backgroundColor': '#00D4FF',
                    'borderRadius': '4px',
                    'marginBottom': '10px'
                }),
                html.Strong("Natalidad"),
                html.Div(f"{tasa_region['natalidad']}‰", style={
                    'fontSize': '18px',
                    'fontWeight': 'bold',
                    'color': '#00D4FF'
                })
            ], style={
                'textAlign': 'center',
                'padding': '15px',
                'backgroundColor': 'white',
                'borderRadius': '8px',
                'border': '1px solid #e2e8f0',
                'flex': '1',
                'margin': '0 5px'
            }),
            
            html.Div([
                html.Div("", style={
                    'width': '100%',
                    'height': '8px',
                    'backgroundColor': '#e2e8f0',
                    'borderRadius': '4px',
                    'marginBottom': '5px'
                }),
                html.Div("", style={
                    'width': f"{min(tasa_region['mortalidad'] * 4, 100)}%",
                    'height': '8px',
                    'backgroundColor': '#FF6B6B',
                    'borderRadius': '4px',
                    'marginBottom': '10px'
                }),
                html.Strong("Mortalidad"),
                html.Div(f"{tasa_region['mortalidad']}‰", style={
                    'fontSize': '18px',
                    'fontWeight': 'bold',
                    'color': '#FF6B6B'
                })
            ], style={
                'textAlign': 'center',
                'padding': '15px',
                'backgroundColor': 'white',
                'borderRadius': '8px',
                'border': '1px solid #e2e8f0',
                'flex': '1',
                'margin': '0 5px'
            })
        ], style={'display': 'flex', 'gap': '10px'})
    ])

    # -------- GRÁFICO DE POBLACIÓN HISTÓRICA --------
    años, poblaciones = obtener_datos_poblacion_historica(nombre_pais)
    
    fig_historia = go.Figure()
    fig_historia.add_trace(go.Scatter(
        x=años,
        y=poblaciones,
        mode='lines+markers',
        name='Población',
        line=dict(color='#00D4FF', width=4),
        marker=dict(size=6, color='#00D4FF'),
        hovertemplate='<b>Año:</b> %{x}<br><b>Población:</b> %{y:,}<extra></extra>'
    ))
    
    fig_historia.update_layout(
        title=f'📈 Evolución de la Población - {data["nombre"]}',
        xaxis_title='Año',
        yaxis_title='Población',
        template='plotly_white',
        height=400,
        font=dict(color='#1e293b'),
        margin=dict(l=60, r=40, t=60, b=60)
    )

    # -------- GRÁFICO DE COMPARACIÓN DE TASAS --------
    regiones = list(REGION_COLORS.keys())[:-1]  # Excluir "World"
    natalidad = [tasas.get(region, {"natalidad": 15})["natalidad"] for region in regiones]
    mortalidad = [tasas.get(region, {"mortalidad": 8})["mortalidad"] for region in regiones]
    colores = [REGION_COLORS[region] for region in regiones]
    
    fig_tasas = go.Figure()
    
    fig_tasas.add_trace(go.Bar(
        name='Natalidad',
        x=regiones,
        y=natalidad,
        marker_color='#00D4FF',
        text=natalidad,
        textposition='auto',
        hovertemplate='<b>%{x}</b><br>Natalidad: %{y}‰<extra></extra>'
    ))
    
    fig_tasas.add_trace(go.Bar(
        name='Mortalidad',
        x=regiones,
        y=mortalidad,
        marker_color='#FF6B6B',
        text=mortalidad,
        textposition='auto',
        hovertemplate='<b>%{x}</b><br>Mortalidad: %{y}‰<extra></extra>'
    ))
    
    fig_tasas.update_layout(
        title='🌍 Comparación de Tasas Demográficas por Región',
        xaxis_title='Región',
        yaxis_title='Tasa (por 1000 habitantes)',
        barmode='group',
        template='plotly_white',
        height=400,
        font=dict(color='#1e293b'),
        margin=dict(l=60, r=40, t=60, b=60)
    )

    mensaje = f"✅ Datos cargados para {data['nombre']}"

    return bandera, info_cards, estadisticas, tasas_demograficas, fig_historia, fig_tasas, mensaje