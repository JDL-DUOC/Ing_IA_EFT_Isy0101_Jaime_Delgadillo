# Reglamento Observer

## Sistema de Agente RAG con Observabilidad para el Reglamento Académico de Duoc UC

---

## Descripción del Proyecto

**Reglamento Observer** es un sistema basado en agentes de Inteligencia Artificial que implementa un pipeline **RAG (Retrieval-Augmented Generation)** para consultar el Reglamento Académico de Duoc UC (Resolución N°03/2024).

El sistema utiliza **LangChain** para la orquestación del agente, **Sentence-Transformers** para generación de embeddings, **FAISS** como motor de búsqueda vectorial y **Streamlit** para la visualización de métricas de observabilidad.

El objetivo principal es construir un asistente inteligente capaz de responder consultas sobre el reglamento académico, incorporando medición de calidad, trazabilidad y monitoreo del comportamiento del agente.

---

# Características Principales

- **Agente Inteligente**
  - Implementado con LangChain.
  - Utiliza herramientas de clasificación, búsqueda RAG y consulta general.

- **Pipeline RAG**
  - Procesamiento del documento PDF.
  - Fragmentación del contenido.
  - Generación de embeddings semánticos.
  - Búsqueda mediante similitud vectorial con FAISS.

- **Memoria Conversacional**
  - Memoria de corto plazo con historial de conversación.
  - Registro de temas consultados.

- **Observabilidad del Sistema**
  - Medición de latencia.
  - Evaluación de precisión.
  - Análisis de consistencia.
  - Control de consumo de tokens.
  - Detección de anomalías.

- **Dashboard Interactivo**
  - Visualización mediante Streamlit y Plotly.
  - Consulta de métricas y trazas de ejecución.

- **Seguridad**
  - Sanitización de información personal.
  - Manejo controlado de errores.
  - Límites de ejecución del agente.

---

# Arquitectura del Sistema

```
Usuario
   |
   v
+----------------------------+
|      Agente LangChain      |
|                            |
| - Clasificación consulta   |
| - Búsqueda RAG             |
| - Consulta general         |
|                            |
| Memoria conversación       |
+----------------------------+
             |
             v
+----------------------------+
|        Pipeline RAG        |
|                            |
| PDF Reglamento Académico   |
|          |                 |
|          v                 |
| Embeddings                 |
| Sentence-Transformers      |
|          |                 |
|          v                 |
| FAISS                      |
| Índice Vectorial           |
+----------------------------+
             |
             v
+----------------------------+
|      Observabilidad        |
|                            |
| Métricas                  |
| Dashboard Streamlit       |
| Análisis de anomalías     |
+----------------------------+
```

---

# Estructura del Proyecto

```
Reglamento_Observer/

├── Entrega_Final_Jaime_Delgadillo_IA.ipynb
├── dashboard.py
├── requirements.txt
├── README.md

├── RES-VRA-03-2024-NUEVO-REGLAMENTO-ACADÉMICO63-1.pdf

├── output/
│   ├── traces.jsonl
│   ├── resumen.json
│   └── recomendaciones.json

```

---

# Instalación y Configuración

## 1. Clonar repositorio

```bash
git clone https://github.com/tu-usuario/reglamento-observer.git

cd reglamento-observer
```

---

## 2. Crear entorno virtual

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / Mac

```bash
python -m venv venv

source venv/bin/activate
```

---

## 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

---

## 4. Configurar GitHub Models

Editar la primera celda del notebook:

```python
os.environ["GITHUB_TOKEN"] = "tu_token"
```

Ejemplo:

```python
os.environ["GITHUB_TOKEN"] = "ghp_xxxxxxxxxxxxxxxxxxxx"
```

El token debe generarse desde la configuración de GitHub.

---

## 5. Configurar LangSmith (Opcional)

Para habilitar trazabilidad avanzada:

```python
os.environ["LANGSMITH_API_KEY"] = "tu_api_key"

os.environ["LANGCHAIN_TRACING_V2"] = "true"

os.environ["LANGCHAIN_PROJECT"] = "reglamento-observer"
```

---

# Ejecución

## Opción 1: Notebook Jupyter

```bash
jupyter notebook Entrega_Final_Jaime_Delgadillo_IA.ipynb
```

Ejecutar las celdas en orden secuencial.

---

## Opción 2: Dashboard de Observabilidad

```bash
streamlit run dashboard.py
```

El dashboard estará disponible en:

```
http://localhost:8501
```

---

# Dashboard de Observabilidad

El dashboard permite visualizar:

| Sección | Descripción |
|---|---|
| Métricas principales | Latencia, precisión, consistencia y tokens |
| Gráficos | Evolución de calidad y tiempos de respuesta |
| Consultas | Distribución de tipos de preguntas |
| Anomalías | Detección automática de problemas |
| Recomendaciones | Mejoras priorizadas del sistema |
| Trazas | Historial completo de ejecuciones |

---

# Métricas Implementadas

| Métrica | Descripción | Umbral |
|---|---|---|
| Latencia | Tiempo de respuesta del agente | OK: <3000 ms |
| Precisión | Uso correcto del reglamento | Mínimo 80% |
| Consistencia | Detección de respuestas incorrectas | Mínimo 90% |
| Tokens | Consumo estimado del modelo | OK: <500 |
| Anomalías | Detección de comportamientos inesperados | Automático |

---

# Tecnologías Utilizadas

| Componente | Tecnología |
|---|---|
| Framework Agente | LangChain |
| Modelo LLM | GPT-4o-mini mediante GitHub Models |
| Embeddings | Sentence-Transformers |
| Modelo Embedding | all-MiniLM-L6-v2 |
| Base Vectorial | FAISS |
| Dashboard | Streamlit + Plotly |
| Procesamiento PDF | pdfplumber |
| Análisis Datos | Pandas / NumPy |
| Observabilidad | LangSmith |

---

# Herramientas del Agente

| Herramienta | Función | Ejemplo |
|---|---|---|
| clasificar_consulta | Identifica intención de la consulta | "¿Cuál es la nota mínima?" |
| buscar_en_reglamento_tool | Consulta información mediante RAG | "¿Qué indica el artículo 37?" |
| consulta_general | Responde preguntas generales | "¿Qué es un técnico?" |

---

# Comandos Disponibles

| Comando | Función |
|---|---|
| `/salir` | Finalizar conversación |
| `/memoria` | Mostrar estado de memoria |
| `/limpiar` | Reiniciar conversación |
| `/resumen` | Mostrar métricas |
| `/recomendaciones` | Mostrar mejoras sugeridas |

---

# Seguridad y Ética

## Protección de información personal

El sistema incorpora sanitización de datos personales:

Ejemplo:

```
12.345.678-9 → [RUT]

usuario@email.com → [EMAIL]

+56912345678 → [TELEFONO]
```

## Control del Agente

Implementaciones realizadas:

- Manejo de excepciones.
- Límite máximo de iteraciones.
- Control de tamaño de fragmentos.
- Control de memoria conversacional.
- Manejo de errores y reintentos.

---

# Recomendaciones Generadas

El sistema genera recomendaciones según impacto:

| Prioridad | Área | Descripción |
|---|---|---|
| CRÍTICA | Latencia | Optimizar tiempos de respuesta |
| ALTA | Precisión | Mejorar recuperación del reglamento |
| MEDIA | Consistencia | Reducir respuestas incorrectas |
| BAJA | Escalabilidad | Incorporar persistencia y Docker |

---

# Autor

**Jaime Delgadillo López**

Ingeniería de Soluciones con IA - ISY0101  
Duoc UC - Julio 2026

---

# Licencia

Proyecto desarrollado con fines académicos para la asignatura:

**ISY0101 - Ingeniería de Soluciones con Inteligencia Artificial**

Duoc UC.

---

