import dash
from dash import html, dcc

dash.register_page(__name__, path="/", name="Inicio", order=0)

layout = html.Div(
    className="warm-minimal-main",
    id="mainContent",
    children=[
        
        # Hero Section
        html.Section(
            className="hero",
            children=[
                html.Div(
                    className="hero-content",
                    children=[
                        html.Div(
                            className="hero-text",
                            children=[
                                html.H2("Jan Lucas Mancinelli Vite", className="hero-tagline"),
                                html.P(
                                    '"Estudiante de Computación Científica. '
                                    'Universidad Nacional Mayor de San Marcos."',
                                    className="hero-description"
                                ),
                                html.Div(
                                    className="hero-cta",
                                    children=[
                                        dcc.Link("Sobre mí", href="#sobre-mi", className="cta-button primary"),
                                        dcc.Link("Ver Proyectos", href="#proyectos", className="cta-button secondary")
                                    ]
                                )
                            ]
                        ),
                        html.Div(
                            className="hero-image",
                            children=[
                                html.Div(
                                    className="profile-frame",
                                    children=[
                                        html.Img(
                                          src="/assets/images/perfil.jpg",
                                          className="profile-photo"  
                                        ),
                                        html.Div(className="decorative-circle circle-1"),
                                        html.Div(className="decorative-circle circle-2"),
                                        html.Div(className="decorative-circle circle-3")
                                    ]
                                )
                            ]
                        )
                    ]
                )
            ]
        ),

        # Sobre Mí
        html.Section(
            id="sobre-mi",
            className="about",
            children=[
                html.H2("Sobre Mí", className="section-title"),
                html.Div(
                    className="about-content",
                    children=[
                        html.Div(
                            className="about-text",
                            children=[
                                html.P([
                                    "Mi nombre es ",
                                    html.Strong("Jan Lucas Mancinelli Vite"),
                                    ". Soy estudiante de pregrado de ",
                                    html.Em("Computación Científica"),
                                    " en la Universidad Nacional Mayor de San Marcos, con gran interés en el desarrollo de software y tecnologías full-stack."
                                ]),
                                html.P(
                                    "Cuento con conocimientos en Python (nivel básico) y Java (nivel básico), aplicados en mi formación universitaria. Soy una persona proactiva, alegre y con gran disposición para el aprendizaje continuo."
                                ),
                                html.P([
                                    "Tengo experiencia en atención al cliente y docencia a través de la enseñanza de Matemática en programas educativos y círculos de estudio, ",
                                    "desarrollando competencias de liderazgo y transmisión de conocimientos. Me considero comprometido, responsable y con iniciativa para asumir nuevos retos."
                                ]),
                                html.P(
                                    "Además, manejo programas de diseño gráfico, lo que complementa mi formación académica y me permite aportar en distintas áreas."
                                ),
                                
                            ]
                        ),
                        html.Div(
                            className="about-stats",
                            children=[
                                html.Div(
                                    className="stat-item",
                                    children=[
                                        html.Div("20+", className="stat-number"),
                                        html.Div("años", className="stat-label")
                                    ]
                                ),
                                html.Div(
                                    className="stat-item",
                                    children=[
                                        html.Div("6to", className="stat-number"),
                                        html.Div("Ciclo", className="stat-label")
                                    ]
                                ),
                                html.Div(
                                    className="stat-item",
                                    children=[
                                        html.Div("4+", className="stat-number"),
                                        html.Div("Proyectos", className="stat-label")
                                    ]
                                ),
                                html.Div(
                                    className="stat-item",
                                    children=[
                                        html.Div("3", className="stat-number"),
                                        html.Div("Certificados", className="stat-label")
                                    ]
                                )
                            ]
                        )
                    ]
                )
            ]
        ),

        # Proyectos Destacados
        html.Section(
            id="proyectos",
            className="section",
            children=[
                html.H2("Proyectos Destacados", className="section-title"),
                html.Div(
                    className="projects-grid",
                    children=[
                        html.Div(
                            className="project-card",
                            children=[
                                html.Div(
                                    className="project-image",
                                    children=[
                                        html.Img(
                                            src="/assets/images/mentes_maestras.jpg",
                                            className="project-img")]
                                ),
                                html.Div(
                                    className="project-content",
                                    children=[
                                        html.H3("Círculo de Estudio 'Mentes Maestras'", className="project-title"),
                                        html.P(
                                            "Fundador y organizador de espacio académico independiente para reforzamiento en Matemática dirigido a estudiantes de nivel secundaria.",
                                            className="project-description"
                                        ),
                                        html.Div(
                                            className="project-tags",
                                            children=[
                                                html.Span("Educación", className="project-tag"),
                                                html.Span("Liderazgo", className="project-tag"),
                                                html.Span("Matemática", className="project-tag")
                                            ]
                                        ),
                                        html.A(
                                            "Ver más",
                                            href="#",
                                            className="project-link",
                                            target="_blank"
                                        )
                                    ]
                                )
                            ]
                        ),
                        html.Div(
                            className="project-card",
                            children=[
                                html.Div(
                                    className="project-image",
                                    children=[
                                        html.Img(
                                            src="/assets/images/proyecto_social.jpg",
                                            className="project-img")]
                                ),
                                html.Div(
                                    className="project-content",
                                    children=[
                                        html.H3("Proyecto Social 2024 - Chilca", className="project-title"),
                                        html.P(
                                            "Docente voluntario de Matemática para niños de nivel secundaria, desarrollando sesiones de aprendizaje y material didáctico personalizado.",
                                            className="project-description"
                                        ),
                                        html.Div(
                                            className="project-tags",
                                            children=[
                                                html.Span("Voluntariado", className="project-tag"),
                                                html.Span("Educación", className="project-tag"),
                                                html.Span("Social", className="project-tag")
                                            ]
                                        ),
                                        html.A(
                                            "Ver más",
                                            href="#",
                                            className="project-link",
                                            target="_blank"
                                        )
                                    ]
                                )
                            ]
                        ),
                        html.Div(
                            className="project-card",
                            children=[
                                html.Div(
                                    className="project-image",
                                    children=[
                                        html.Img(
                                            src="/assets/images/concurso_matematica.jpg",
                                            className="project-img",)]
                                ),
                                html.Div(
                                    className="project-content",
                                    children=[
                                        html.H3("Concurso Nacional de Matemática Binaria", className="project-title"),
                                        html.P(
                                            "Coordinador y orientador en eventos educativos, organizando actividades recreativas y de esparcimiento para estudiantes.",
                                            className="project-description"
                                        ),
                                        html.Div(
                                            className="project-tags",
                                            children=[
                                                html.Span("Eventos", className="project-tag"),
                                                html.Span("Coordinación", className="project-tag"),
                                                html.Span("Educación", className="project-tag")
                                            ]
                                        ),
                                        html.A(
                                            "Ver más",
                                            href="#",
                                            className="project-link",
                                            target="_blank"
                                        )
                                    ]
                                )
                            ]
                        )
                    ]
                )
            ]
        ),

        # Áreas de Experiencia
        html.Section(
            id="habilidades",
            className="skills",
            children=[
                html.H2("Áreas de Experiencia", className="section-title"),
                html.Div(
                    className="skills-container",
                    children=[
                        html.Div(
                            className="skill-category",
                            children=[
                                html.H3("Lenguajes de Programación", className="skill-category-title"),
                                html.Div(
                                    className="skills-grid",
                                    children=[
                                        html.Div(
                                            className="skill-item",
                                            children=[
                                                html.Div("Python", className="skill-name")
                                            ]
                                        ),
                                        html.Div(
                                            className="skill-item",
                                            children=[
                                                html.Div("Java", className="skill-name")
                                            ]
                                        ),
                                        html.Div(
                                            className="skill-item",
                                            children=[
                                                html.Div("SQL", className="skill-name")
                                            ]
                                        ),
                                        html.Div(
                                            className="skill-item",
                                            children=[
                                                html.Div("C++", className="skill-name")
                                            ]
                                        )
                                    ]
                                )
                            ]
                        ),
                        html.Div(
                            className="skill-category",
                            children=[
                                html.H3("Desarrollo Web", className="skill-category-title"),
                                html.Div(
                                    className="skills-grid",
                                    children=[
                                        html.Div(
                                            className="skill-item",
                                            children=[
                                                html.Div("HTML", className="skill-name")
                                            ]
                                        ),
                                        html.Div(
                                            className="skill-item",
                                            children=[
                                                html.Div("CSS", className="skill-name")
                                            ]
                                        ),
                                        html.Div(
                                            className="skill-item",
                                            children=[
                                                html.Div("JavaScript", className="skill-name")
                                            ]
                                        ),
                                        html.Div(
                                            className="skill-item",
                                            children=[
                                                html.Div("Django", className="skill-name")
                                            ]
                                        )
                                    ]
                                )
                            ]
                        ),
                        html.Div(
                            className="skill-category",
                            children=[
                                html.H3("Herramientas & Competencias", className="skill-category-title"),
                                html.Div(
                                    className="skills-grid",
                                    children=[
                                        html.Div(
                                            className="skill-item",
                                            children=[
                                                html.Div("Git", className="skill-name")
                                            ]
                                        ),
                                        html.Div(
                                            className="skill-item",
                                            children=[
                                                html.Div("Figma", className="skill-name")
                                            ]
                                        ),
                                        html.Div(
                                            className="skill-item",
                                            children=[
                                                html.Div("Excel", className="skill-name")
                                            ]
                                        ),
                                        html.Div(
                                            className="skill-item",
                                            children=[
                                                html.Div("Docencia", className="skill-name")
                                            ]
                                        )
                                    ]
                                )
                            ]
                        )
                    ]
                )
            ]
        ),

        # Experiencia Laboral
        html.Section(
            id="experiencia",
            className="section",
            children=[
                html.H2("Experiencia Laboral", className="section-title"),
                html.Div(
                    className="experience-timeline",
                    children=[
                        html.Div(
                            className="experience-item",
                            children=[
                                html.Div(className="experience-dot"),
                                html.Div(
                                    className="experience-content",
                                    children=[
                                        html.H3("Bolsista - Oficina General de Bienestar Universitario"),
                                        html.P("UNMSM | Marzo 2025 – Actualidad", className="experience-date"),
                                        html.Ul([
                                            html.Li("Revisión diaria del correo institucional de la Unidad"),
                                            html.Li("Descarga, organización y archivo de información"),
                                            html.Li("Elaboración y actualización de reportes en Excel"),
                                            html.Li("Colaboración en tareas asignadas relacionadas con la unidad")
                                        ], className="experience-tasks")
                                    ]
                                )
                            ]
                        ),
                        html.Div(
                            className="experience-item",
                            children=[
                                html.Div(className="experience-dot"),
                                html.Div(
                                    className="experience-content",
                                    children=[
                                        html.H3("Asesor de Experiencia - Cineplanet"),
                                        html.P("DSPM | Septiembre 2024 - Octubre 2024", className="experience-date"),
                                        html.Ul([
                                            html.Li("Atención al cliente"),
                                            html.Li("Organización de los productos"),
                                            html.Li("Limpieza del establecimiento"),
                                            html.Li("Trabajo en equipo")
                                        ], className="experience-tasks")
                                    ]
                                )
                            ]
                        ),
                        html.Div(
                            className="experience-item",
                            children=[
                                html.Div(className="experience-dot"),
                                html.Div(
                                    className="experience-content",
                                    children=[
                                        html.H3("Asistente - Minimarket Aracely"),
                                        html.P("Mayo 2022 - Junio 2023", className="experience-date"),
                                        html.Ul([
                                            html.Li("Atención al cliente"),
                                            html.Li("Organización de los productos a vender")
                                        ], className="experience-tasks")
                                    ]
                                )
                            ]
                        )
                    ]
                )
            ]
        ),

        # Certificaciones
        html.Section(
            id="certificaciones",
            className="section",
            children=[
                html.H2("Certificaciones", className="section-title"),
                html.Div(
                    className="certifications-grid",
                    children=[
                        html.Div(
                            className="certification-card",
                            children=[
                                html.H3("Learn to Install CCTV (A-Z)"),
                                html.P("UDEMY | Enero 2025", className="certification-date"),
                                html.P("4.5 horas de contenido especializado", className="certification-desc")
                            ]
                        ),
                        html.Div(
                            className="certification-card",
                            children=[
                                html.H3("Estrategias Ágiles para Empresas"),
                                html.P("Fundación Romero | 2024", className="certification-date"),
                                html.P("3 horas lectivas", className="certification-desc")
                            ]
                        ),
                        html.Div(
                            className="certification-card",
                            children=[
                                html.H3("Desarrollo Web con Python"),
                                html.P("UDEMY | En curso", className="certification-date"),
                                html.P("Django, Flask, Bases de Datos", className="certification-desc")
                            ]
                        )
                    ]
                )
            ]
        ),

        # Mis Pasiones
        html.Section(
            id="pasiones",
            className="section",
            children=[
                html.H2("Mis Pasiones", className="section-title"),
                html.Div(
                    className="interests-grid",
                    children=[
                        html.Div(
                            className="interest-card",
                            children=[
                                html.Div("👨‍🏫", className="interest-icon"),
                                html.H3("Docencia & Educación", className="interest-title"),
                                html.P(
                                    "Me apasiona enseñar y crear espacios de aprendizaje donde los estudiantes puedan desarrollar su potencial matemático y científico.",
                                    className="interest-description"
                                )
                            ]
                        ),
                        html.Div(
                            className="interest-card",
                            children=[
                                html.Div("💻", className="interest-icon"),
                                html.H3("Desarrollo Full-Stack", className="interest-title"),
                                html.P(
                                    "Disfruto crear soluciones tecnológicas completas, desde el backend hasta la experiencia de usuario final.",
                                    className="interest-description"
                                )
                            ]
                        ),
                        html.Div(
                            className="interest-card",
                            children=[
                                html.Div("🎨", className="interest-icon"),
                                html.H3("Diseño & Creatividad", className="interest-title"),
                                html.P(
                                    "Combino mis conocimientos en diseño gráfico con el desarrollo para crear interfaces atractivas y funcionales.",
                                    className="interest-description"
                                )
                            ]
                        )
                    ]
                )
            ]
        ),

        # Script para smooth scrolling
        dcc.Location(id='url', refresh=False),
        html.Script('''
            document.addEventListener('DOMContentLoaded', function() {
                document.querySelectorAll('a[href^="#"]').forEach(anchor => {
                    anchor.addEventListener('click', function (e) {
                        e.preventDefault();
                        const targetId = this.getAttribute('href');
                        if (targetId === '#') return;
                        
                        const targetElement = document.querySelector(targetId);
                        if (targetElement) {
                            targetElement.scrollIntoView({
                                behavior: 'smooth',
                                block: 'start'
                            });
                        }
                    });
                });
            });
        ''')
    ]
)