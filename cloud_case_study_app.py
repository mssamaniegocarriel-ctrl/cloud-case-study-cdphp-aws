import streamlit as st

st.set_page_config(
    page_title="CDPHP + AWS | Cloud Computing Case Study",
    page_icon="☁️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Sans:wght@300;400;500;600&family=JetBrains+Mono:wght@400;600&display=swap');

:root {
    --bg: #0a0f1a;
    --bg2: #111827;
    --bg3: #1a2438;
    --accent: #ff9900;
    --accent2: #00d4aa;
    --accent3: #4a9eff;
    --text: #e8edf5;
    --text2: #8a9bb5;
    --border: rgba(255,153,0,0.15);
}

#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 0.5rem 2rem 1rem 2rem !important; max-width: 100% !important; }
[data-testid="stAppViewContainer"] { background: var(--bg) !important; }
[data-testid="stHeader"] { display: none !important; }

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: var(--bg) !important;
    color: var(--text) !important;
}

.nav-bar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0.6rem 0;
    border-bottom: 1px solid var(--border);
    margin-bottom: 0.8rem;
}

.progress-bar {
    flex: 1;
    height: 3px;
    background: var(--bg3);
    border-radius: 4px;
    margin: 0 1.5rem;
    overflow: hidden;
}

.progress-fill {
    height: 100%;
    background: linear-gradient(90deg, var(--accent), var(--accent3));
    border-radius: 4px;
}

.slide-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.75rem;
    color: var(--accent);
    white-space: nowrap;
}

.slide {
    background: var(--bg2);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.8rem 2.5rem;
    position: relative;
    overflow: hidden;
}

.slide::before {
    content: '';
    position: absolute;
    top: 0; left: 0;
    width: 4px; height: 100%;
    background: linear-gradient(180deg, var(--accent), var(--accent3));
}

.slide-title-bg {
    background: linear-gradient(135deg, #0a0f1a 0%, #1f1500 50%, #0a1628 100%);
    border: 1px solid rgba(255,153,0,0.25);
    border-radius: 12px;
    padding: 2.5rem;
    text-align: center;
}

.slide-number {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    color: var(--accent);
    letter-spacing: 0.2em;
    text-transform: uppercase;
}

h1.main-title {
    font-family: 'DM Serif Display', serif;
    font-size: 2.6rem;
    color: var(--text);
    line-height: 1.1;
    margin: 0.5rem 0;
}

h2.slide-heading {
    font-family: 'DM Serif Display', serif;
    font-size: 1.7rem;
    color: var(--text);
    margin: 0.2rem 0;
}

.accent-line {
    width: 50px; height: 3px;
    background: linear-gradient(90deg, var(--accent), var(--accent3));
    border-radius: 2px;
    margin: 0.6rem 0;
}
.accent-line-center { margin: 0.6rem auto; }

.step-card {
    background: var(--bg3);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 0.8rem 1rem;
    margin: 0.4rem 0;
    display: flex;
    align-items: flex-start;
    gap: 0.8rem;
}

.step-num {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    color: var(--accent);
    background: rgba(255,153,0,0.1);
    border: 1px solid rgba(255,153,0,0.3);
    border-radius: 5px;
    padding: 0.15rem 0.4rem;
    white-space: nowrap;
    margin-top: 0.1rem;
}

.step-text { font-size: 0.88rem; color: var(--text); line-height: 1.4; }
.step-sub { font-size: 0.78rem; color: var(--text2); margin-top: 0.15rem; }

.tag {
    display: inline-block;
    background: rgba(255,153,0,0.1);
    border: 1px solid rgba(255,153,0,0.3);
    color: var(--accent);
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    padding: 0.15rem 0.6rem;
    border-radius: 20px;
    margin: 0.15rem;
}

.highlight-box {
    background: rgba(255,153,0,0.05);
    border: 1px solid rgba(255,153,0,0.2);
    border-radius: 8px;
    padding: 1rem 1.2rem;
    margin: 0.5rem 0;
}

.metric-card {
    background: var(--bg3);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 1rem;
    text-align: center;
    margin: 0.4rem 0;
}
.metric-value {
    font-family: 'JetBrains Mono', monospace;
    font-size: 2rem;
    font-weight: 600;
    color: var(--accent);
}
.metric-label {
    font-size: 0.75rem;
    color: var(--text2);
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin-top: 0.2rem;
}

.quote-box {
    background: rgba(74,158,255,0.05);
    border-left: 3px solid #4a9eff;
    border-radius: 0 8px 8px 0;
    padding: 1rem 1.2rem;
    margin: 0.5rem 0;
    font-style: italic;
    color: var(--text2);
    font-size: 0.85rem;
}

div[data-testid="column"] button {
    background: var(--bg3) !important;
    border: 1px solid var(--border) !important;
    color: var(--text) !important;
    border-radius: 8px !important;
    width: 100% !important;
}
div[data-testid="column"] button:hover {
    border-color: var(--accent) !important;
    color: var(--accent) !important;
}
</style>
""", unsafe_allow_html=True)

TOTAL_SLIDES = 7

if 'slide' not in st.session_state:
    st.session_state.slide = 1

slide = st.session_state.slide
progress = slide / TOTAL_SLIDES

st.markdown(f"""
<div class='nav-bar'>
    <span class='slide-label'>CDPHP + AWS — Cloud Computing Case Study</span>
    <div class='progress-bar'>
        <div class='progress-fill' style='width:{progress*100:.0f}%'></div>
    </div>
    <span class='slide-label'>{slide:02d} / {TOTAL_SLIDES:02d}</span>
</div>
""", unsafe_allow_html=True)

col_prev, col_next = st.columns([1, 1])
with col_prev:
    if st.button("← Anterior") and slide > 1:
        st.session_state.slide -= 1
        st.rerun()
with col_next:
    if st.button("Siguiente →") and slide < TOTAL_SLIDES:
        st.session_state.slide += 1
        st.rerun()

st.markdown("<div style='margin-bottom:0.6rem'></div>", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# SLIDE 1 — PORTADA
# ─────────────────────────────────────────────
if slide == 1:
    st.markdown("""
    <div class='slide-title-bg'>
        <div class='slide-number' style='margin-bottom:0.5rem;'>CASE STUDY · CLOUD COMPUTING · AWS</div>
        <h1 class='main-title'>CDPHP: Transformando Datos<br>de Salud con AWS</h1>
        <div class='accent-line accent-line-center'></div>
        <p style='color:#8a9bb5;font-size:0.95rem;margin:0.5rem 0;'>
            Cómo Capital District Physicians' Health Plan automatizó el procesamiento
            de registros médicos y mejoró su eficiencia en un 60%
        </p>
        <p style='color:#8a9bb5;font-size:0.88rem;margin-top:0.8rem;'>
            Presentado por: Equipo de Transformación de Datos, CDPHP
        </p>
        <div style='margin:1rem 0;'>
            <span class='tag'>AWS Cloud</span>
            <span class='tag'>Amazon Comprehend Medical</span>
            <span class='tag'>Amazon SageMaker</span>
            <span class='tag'>Amazon Textract</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
# SLIDE 2 — INTRODUCCIÓN / PROBLEMA
# ─────────────────────────────────────────────
elif slide == 2:
    st.markdown("""
    <div class='slide'>
        <div class='slide-number'>02 · EL PROBLEMA DE NEGOCIO</div>
        <h2 class='slide-heading'>Datos clínicos atrapados en formato no estructurado</h2>
        <div class='accent-line'></div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("<p style='color:#ff9900;font-size:0.78rem;text-transform:uppercase;margin-bottom:0.5rem;'>Quiénes somos</p>", unsafe_allow_html=True)
        for txt, sub in [
            ("CDPHP", "Aseguradora de salud sin ánimo de lucro, fundada por médicos en 1984."),
            ("400.000 miembros", "Atendidos a través de más de 10.000 proveedores y profesionales en el estado de Nueva York."),
            ("Cliente de AWS desde hace 8 años", "Buscábamos modernizar nuestra infraestructura de datos para escalar."),
        ]:
            st.markdown(f"""
            <div class='step-card'>
                <div><div class='step-text'><strong>{txt}</strong></div>
                <div class='step-sub'>{sub}</div></div>
            </div>""", unsafe_allow_html=True)

    with col2:
        st.markdown("<p style='color:#e74c6f;font-size:0.78rem;text-transform:uppercase;margin-bottom:0.5rem;'>El reto</p>", unsafe_allow_html=True)
        for txt, sub in [
            ("Registros médicos no estructurados", "Historiales clínicos, transcripciones de audio y documentos en texto libre, difíciles de analizar."),
            ("Procesamiento manual y lento", "Extraer, procesar y organizar registros médicos requería trabajo intensivo de nuestro equipo."),
            ("Reportes HEDIS de 4-5 días", "Tres científicos de datos dedicados casi en exclusiva a generar informes de calidad asistencial."),
        ]:
            st.markdown(f"""
            <div class='step-card' style='border-left:3px solid #e74c6f;'>
                <div><div class='step-text'><strong>{txt}</strong></div>
                <div class='step-sub'>{sub}</div></div>
            </div>""", unsafe_allow_html=True)

    st.markdown("""
    <div class='quote-box'>
        "No teníamos la capacidad de desarrollar una solución propia en un plazo razonable."
        — Matthew Pietrzykowski, Director de Ciencia de Datos y Analítica Transformacional, CDPHP
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
# SLIDE 3 — SERVICIOS CLOUD
# ─────────────────────────────────────────────
elif slide == 3:
    st.markdown("""
    <div class='slide'>
        <div class='slide-number'>03 · SERVICIOS CLOUD UTILIZADOS</div>
        <h2 class='slide-heading'>Tres servicios de AWS, una solución integrada</h2>
        <div class='accent-line'></div>
    </div>
    """, unsafe_allow_html=True)

    servicios = [
        ("Amazon Textract", "Extrae texto, escritura a mano y datos de cualquier documento — incluso historiales escritos a mano.",
         "Convierte documentos físicos y escaneados en texto procesable por nuestros modelos."),
        ("Amazon Comprehend Medical", "Servicio de NLP elegible para HIPAA que usa Machine Learning para extraer información médica de texto no estructurado.",
         "Normaliza información de fuentes y formatos distintos en un formato común analizable. Asigna una puntuación de confianza a cada dato extraído."),
        ("Amazon SageMaker", "Plataforma para construir, entrenar y desplegar modelos de Machine Learning a escala.",
         "Utiliza la información médica extraída para el diseño y entrenamiento de nuevos modelos predictivos."),
    ]

    for nombre, desc, uso in servicios:
        st.markdown(f"""
        <div class='step-card'>
            <span class='step-num'>AWS</span>
            <div>
                <div class='step-text'><strong>{nombre}</strong></div>
                <div class='step-sub'>{desc}</div>
                <div class='step-sub' style='color:#00d4aa;margin-top:0.3rem;'>→ {uso}</div>
            </div>
        </div>""", unsafe_allow_html=True)

    st.markdown("""
    <div class='highlight-box'>
        <p style='color:#8a9bb5;font-size:0.8rem;margin:0;'>
            Además contamos con <span style='color:#ff9900;'>AWS Professional Services</span> —
            un equipo de expertos que nos ayudó a diseñar una arquitectura modular,
            serverless y escalable a cualquier caso de uso futuro.
        </p>
    </div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# SLIDE 4 — PIPELINE TÉCNICO
# ─────────────────────────────────────────────
elif slide == 4:
    st.markdown("""
    <div class='slide'>
        <div class='slide-number'>04 · INSIGHTS TÉCNICOS</div>
        <h2 class='slide-heading'>El pipeline de datos, paso a paso</h2>
        <div class='accent-line'></div>
    </div>
    """, unsafe_allow_html=True)

    pasos = [
        ("01", "Ingesta de documentos", "Historiales médicos, transcripciones de audio y documentos escaneados entran al pipeline en sus formatos originales."),
        ("02", "Extracción con Amazon Textract", "Se extrae el texto, incluida la escritura a mano, de cada documento — incluso de tablas y formularios."),
        ("03", "Procesamiento con Amazon Comprehend Medical", "El NLP médico identifica entidades clínicas relevantes y asigna una puntuación de confianza a cada una."),
        ("04", "Filtrado por calidad", "Solo los datos con puntuación de confianza suficiente avanzan en el pipeline — un primer filtro de fiabilidad."),
        ("05", "Normalización y carga", "La información se transforma a un formato común y consultable, disponible para toda la organización."),
        ("06", "Entrenamiento con Amazon SageMaker", "Los datos normalizados alimentan modelos de ML para casos de uso como el ajuste de riesgo."),
    ]

    for num, titulo, desc in pasos:
        st.markdown(f"""
        <div class='step-card'>
            <span class='step-num'>{num}</span>
            <div><div class='step-text'><strong>{titulo}</strong></div>
            <div class='step-sub'>{desc}</div></div>
        </div>""", unsafe_allow_html=True)

    st.markdown("""
    <div class='highlight-box'>
        <p style='color:#8a9bb5;font-size:0.8rem;margin:0;'>
            <strong style='color:#ff9900;'>Lección clave:</strong> diseñar el pipeline de forma modular y serverless
            permite escalar a nuevos tipos de datos sin rediseñar la arquitectura completa.
        </p>
    </div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# SLIDE 5 — IMPACTO EN EL NEGOCIO
# ─────────────────────────────────────────────
elif slide == 5:
    st.markdown("""
    <div class='slide'>
        <div class='slide-number'>05 · IMPACTO EN EL NEGOCIO</div>
        <h2 class='slide-heading'>Resultados medibles</h2>
        <div class='accent-line'></div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    metrics = [
        ("60%", "Mejora en eficiencia general"),
        ("2x / día", "Reportes HEDIS (antes: 4–5 días)"),
        ("3.000 / semana", "Registros médicos procesados"),
    ]
    for col, (val, lab) in zip([col1, col2, col3], metrics):
        with col:
            st.markdown(f"""
            <div class='metric-card'>
                <div class='metric-value'>{val}</div>
                <div class='metric-label'>{lab}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown("<div style='margin:0.8rem 0;'></div>", unsafe_allow_html=True)

    for num, titulo, desc in [
        ("01", "De proceso manual a automatizado", "7 millones de registros históricos procesados durante la migración inicial — ahora en flujo continuo automatizado."),
        ("02", "Liberación de talento especializado", "Los 3 científicos de datos dedicados a reportes manuales ahora se centran en diseñar soluciones innovadoras."),
        ("03", "Mayor agilidad ante necesidades del negocio", "Respondemos más rápido a los stakeholders gracias a la escalabilidad y modularidad de AWS."),
        ("04", "Plan de crecimiento", "Objetivo: duplicar el volumen de registros procesados semanalmente durante el próximo año."),
    ]:
        st.markdown(f"""
        <div class='step-card'>
            <span class='step-num'>{num}</span>
            <div><div class='step-text'><strong>{titulo}</strong></div>
            <div class='step-sub'>{desc}</div></div>
        </div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# SLIDE 6 — CONEXIÓN CON ANÁLISIS PREDICTIVO
# ─────────────────────────────────────────────
elif slide == 6:
    st.markdown("""
    <div class='slide'>
        <div class='slide-number'>06 · POR QUÉ IMPORTA</div>
        <h2 class='slide-heading'>De datos no estructurados a decisiones clínicas</h2>
        <div class='accent-line'></div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("<p style='color:#00d4aa;font-size:0.78rem;text-transform:uppercase;margin-bottom:0.5rem;'>Lo que esto habilita</p>", unsafe_allow_html=True)
        for txt, sub in [
            ("Datos listos para Machine Learning", "Información clínica normalizada y consultable — la base para cualquier modelo predictivo."),
            ("Ajuste de riesgo más preciso", "Con datos de mejor calidad, los modelos de ajuste de riesgo reflejan mejor el estado real de los pacientes."),
            ("Cumplimiento normativo garantizado", "Amazon Comprehend Medical es HIPAA-eligible — la privacidad de los datos clínicos está protegida desde el diseño."),
        ]:
            st.markdown(f"""
            <div class='step-card' style='border-left:3px solid #00d4aa;'>
                <div><div class='step-text'><strong>{txt}</strong></div>
                <div class='step-sub'>{sub}</div></div>
            </div>""", unsafe_allow_html=True)

    with col2:
        st.markdown("<p style='color:#4a9eff;font-size:0.78rem;text-transform:uppercase;margin-bottom:0.5rem;'>Reflexión personal</p>", unsafe_allow_html=True)
        st.markdown("""
        <div class='highlight-box' style='border-color:rgba(74,158,255,0.3);background:rgba(74,158,255,0.05);'>
            <p style='color:#e8edf5;font-size:0.85rem;margin:0;'>
                Este caso conecta directamente con mi proyecto de predicción de readmisión hospitalaria.
                Si los datos clínicos llegaran ya normalizados y de alta calidad gracias a un pipeline
                como el de CDPHP — en lugar de columnas con miles de categorías sin procesar —
                el modelo predictivo tendría información mucho más rica para trabajar:
                diagnósticos estructurados, notas clínicas analizadas, historiales completos.
            </p>
            <p style='color:#8a9bb5;font-size:0.8rem;margin-top:0.6rem;'>
                La calidad del dato en el origen determina el techo de cualquier modelo de ML —
                y este caso demuestra cómo el cloud resuelve ese problema en su raíz.
            </p>
        </div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# SLIDE 7 — CIERRE
# ─────────────────────────────────────────────
elif slide == 7:
    st.markdown("""
    <div class='slide-title-bg' style='padding:2rem;'>
        <div class='slide-number' style='margin-bottom:0.5rem;'>CDPHP · AWS · CLOUD COMPUTING CASE STUDY</div>
        <h1 class='main-title' style='font-size:3rem;'>Gracias</h1>
        <div class='accent-line accent-line-center'></div>
        <p style='color:#8a9bb5;font-size:0.95rem;margin:0.5rem 0;'>
            "Tener todo bajo un mismo techo en AWS, diseñado para trabajar en conjunto,
            hace nuestro trabajo significativamente más fácil."
        </p>
        <p style='color:#8a9bb5;font-size:0.8rem;margin-top:0.3rem;'>— Matthew Pietrzykowski, CDPHP</p>
        <div style='margin:1rem 0;'>
            <span class='tag'>+60% eficiencia</span>
            <span class='tag'>HIPAA-eligible</span>
            <span class='tag'>Pipeline modular</span>
            <span class='tag'>Escalable</span>
        </div>
        <div class='highlight-box' style='max-width:450px;margin:1rem auto 0;'>
            <p style='color:#8a9bb5;font-size:0.78rem;margin:0 0 0.3rem;'>FUENTE</p>
            <p style='font-family:JetBrains Mono,monospace;font-size:0.78rem;color:#ff9900;margin:0;'>
                aws.amazon.com/solutions/case-studies/cdphp-case-study
            </p>
        </div>
        <p style='color:#8a9bb5;margin-top:1.5rem;font-size:0.95rem;'>¿Preguntas?</p>
    </div>
    """, unsafe_allow_html=True)
