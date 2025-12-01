import dash
from dash import html, dcc

app = dash.Dash(
    __name__,
    use_pages=True,  
    suppress_callback_exceptions=True,  
    assets_folder='assets',
    assets_url_path='assets'
)

# === LAYOUT PRINCIPAL ===
app.layout = html.Div([

    # === HEADER PRINCIPAL ===
    html.Header([
        html.Div([
            html.H1("Jan Lucas Mancinelli Vite", className='header-title'),  # Cambiado
            html.P("Estudiante de Computación Científica", className='header-subtitle')  # Cambiado
        ], className='header-content')
    ], className='app-header'),
    
    
    html.Nav([
        html.Div([
            html.Div([
                dcc.Link(
                    f"{page['name']}", 
                    href=page["relative_path"],
                    className='nav-link'
                )
                for page in dash.page_registry.values()
            ], className='nav-links-container')
        ], className='nav-inner')
    ], className='navigation'),
    
    html.Main([
        dash.page_container 
    ], className='main-content'),
    
    html.Footer([
        html.Div([
            html.P("© 2025 Jan Lucas Mancinelli Vite - Portafolio Personal"),  # Cambiado
            html.Div([
                dcc.Link("Inicio", href="/", className='footer-link'),
                dcc.Link("Proyectos", href="/proyectos", className='footer-link'),  # Cambiado
                dcc.Link("Sobre Mí", href="/sobre-mi", className='footer-link'),    # Cambiado
                dcc.Link("Contacto", href="/contacto", className='footer-link')     # Cambiado
            ], className='footer-links')
        ], className='footer-content')
    ], className='app-footer')

], className='app-container')


if __name__ == "__main__":
    app.run(debug=True)