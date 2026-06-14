# Cloud Computing Case Study | CDPHP + AWS

**Mini Proyecto — Ironhack Data Analytics Bootcamp**
**Autora:** Melany Salomé Samaniego Carriel

---

## Objetivo

Investigar y analizar un caso de negocio real que aplique servicios de cloud computing a un proyecto de analítica de datos, presentando los hallazgos en rol de empleada de la empresa investigada.

---

## Caso de estudio seleccionado

**Empresa:** Capital District Physicians' Health Plan Inc. (CDPHP)
**Sector:** Seguros de salud — sin ánimo de lucro
**Proveedor cloud:** Amazon Web Services (AWS)
**Fuente:** [aws.amazon.com/solutions/case-studies/cdphp-case-study](https://aws.amazon.com/solutions/case-studies/cdphp-case-study/)

---

## El problema de negocio

CDPHP, una aseguradora de salud que atiende a 400.000 miembros en el estado de Nueva York, gestionaba a diario grandes volúmenes de registros médicos electrónicos en formato no estructurado (texto libre, transcripciones de audio, documentos escaneados). Esto dificultaba extraer información útil para mejorar la atención a sus miembros. El proceso de generación de reportes HEDIS (medición de calidad asistencial) era manual y tardaba entre 4 y 5 días, ocupando a tres científicos de datos casi en exclusiva.

---

## Servicios de AWS utilizados

| Servicio | Función en el pipeline |
|----------|------------------------|
| **Amazon Textract** | Extrae texto, escritura a mano y datos de documentos escaneados |
| **Amazon Comprehend Medical** | NLP médico (HIPAA-eligible) que extrae y normaliza información clínica de texto no estructurado, asignando una puntuación de confianza a cada dato |
| **Amazon SageMaker** | Construcción, entrenamiento y despliegue de modelos de Machine Learning con los datos normalizados |
| **AWS Professional Services** | Equipo de expertos que ayudó a diseñar una arquitectura modular y serverless |

---

## Insights técnicos

El pipeline sigue un flujo de 6 pasos:

1. Ingesta de documentos en sus formatos originales
2. Extracción de texto con Amazon Textract
3. Procesamiento con Amazon Comprehend Medical — identificación de entidades clínicas
4. Filtrado por puntuación de confianza/calidad
5. Normalización a formato común y consultable
6. Entrenamiento de modelos ML con Amazon SageMaker

**Lección clave:** una arquitectura modular y serverless permite escalar a nuevos tipos de datos sin rediseñar el sistema completo.

---

## Impacto en el negocio

| Métrica | Resultado |
|---------|-----------|
| Mejora en eficiencia general | **+60%** |
| Frecuencia de reportes HEDIS | De 4-5 días → 2 veces al día |
| Registros médicos procesados | 3.000 / semana (objetivo: duplicar) |
| Migración inicial | 7 millones de registros históricos |

---

## Reflexión personal — conexión con mi proyecto

Este caso conecta directamente con mi proyecto final de predicción de readmisión hospitalaria. Si los datos clínicos llegaran ya normalizados gracias a un pipeline como el de CDPHP — en lugar de columnas con cientos de categorías sin procesar (como las columnas `diag_1`, `diag_2`, `diag_3` que tuve que eliminar) — el modelo predictivo dispondría de información mucho más rica: diagnósticos estructurados, notas clínicas analizadas, historiales completos.

**La calidad del dato en el origen determina el techo de cualquier modelo de Machine Learning** — y este caso demuestra cómo el cloud resuelve ese problema desde la raíz.

---

## Presentación

La presentación está construida como una app interactiva de Streamlit con 7 slides, diseñada para una duración de 5 minutos.

### Cómo ejecutar
```bash
pip install streamlit
streamlit run cloud_case_study_app.py
```

### Estructura de las slides
1. Portada
2. El problema de negocio
3. Servicios cloud utilizados
4. Pipeline técnico
5. Impacto en el negocio
6. Por qué importa — conexión con análisis predictivo
7. Cierre
