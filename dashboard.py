# ============================================================
# DASHBOARD DE OBSERVABILIDAD - STREAMLIT
# ISY0101 - Ingenieria de Soluciones con IA | Duoc UC
# Autor: Jaime Delgadillo Lopez
# Fecha: Julio 2026
# ============================================================
# Ejecutar: streamlit run dashboard.py
# ============================================================

import streamlit as st
import json
import pandas as pd
import os
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go

# ============================================================
# CONFIGURACION DE LA PAGINA
# ============================================================

st.set_page_config(
    page_title="Reglamento Observer - Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Reglamento Observer - Dashboard de Observabilidad")
st.caption(f"Actualizado: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")

# ============================================================
# CARGA DE DATOS
# ============================================================

def cargar_resumen():
    """Carga el resumen desde el archivo JSON."""
    try:
        with open("output/resumen.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return None

def cargar_trazas():
    """Carga las trazas desde el archivo JSONL."""
    trazas = []
    try:
        with open("output/traces.jsonl", "r", encoding="utf-8") as f:
            for linea in f:
                if linea.strip():
                    trazas.append(json.loads(linea))
        return trazas
    except FileNotFoundError:
        return []

def cargar_recomendaciones():
    """Carga las recomendaciones desde el archivo JSON."""
    try:
        with open("output/recomendaciones.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return None

# ============================================================
# CARGA DE DATOS
# ============================================================

resumen = cargar_resumen()
trazas = cargar_trazas()
recomendaciones = cargar_recomendaciones()

# ============================================================
# SIDEBAR - INFORMACION GENERAL
# ============================================================

with st.sidebar:
    st.header("📋 Información General")
    
    if resumen:
        st.metric("Total Consultas", resumen.get("total", 0))
        st.metric("Errores", f"{resumen.get('errores', 0)} ({resumen.get('tasa_error', 0)}%)")
        st.metric("Anomalías", len(resumen.get("anomalias", [])))
        
        if resumen.get("langsmith_activo"):
            st.success("✅ LangSmith: ACTIVADO")
        else:
            st.info("ℹ️ LangSmith: NO CONFIGURADO")
    
    st.divider()
    st.caption("Dashboard de observabilidad para el agente académico")

# ============================================================
# FILA 1: METRICAS PRINCIPALES
# ============================================================

st.header("📈 Métricas de Rendimiento")

if resumen:
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric(
            "⏱️ Latencia Promedio",
            f"{resumen.get('latencia_promedio', 0)} ms",
            delta=f"Max: {resumen.get('latencia_max', 0)} ms"
        )
    
    with col2:
        st.metric(
            "🎯 Precisión",
            f"{resumen.get('precision', 0)*100:.0f}%",
            delta=f"Min: {resumen.get('precision_min', 0)*100:.0f}%"
        )
    
    with col3:
        st.metric(
            "🔗 Consistencia",
            f"{resumen.get('consistencia', 0)*100:.0f}%",
            delta=f"Min: {resumen.get('consistencia_min', 0)*100:.0f}%"
        )
    
    with col4:
        st.metric(
            "📝 Tokens Promedio",
            f"{resumen.get('tokens_promedio', 0)}",
            delta="Estimado"
        )
    
    with col5:
        if resumen.get("cuello_botella"):
            cuello = resumen["cuello_botella"]
            st.metric(
                "🚨 Cuello de Botella",
                cuello["herramienta"],
                delta=f"{cuello['latencia_ms']} ms"
            )
        else:
            st.metric("🚨 Cuello de Botella", "No detectado")

# ============================================================
# FILA 2: GRAFICOS
# ============================================================

if trazas:
    st.subheader("📊 Evolución de Métricas")
    
    # Crear DataFrame con trazas
    df = pd.DataFrame(trazas)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Gráfico de latencia por consulta
        fig_latencia = px.bar(
            df,
            x=df.index,
            y="latencia_ms",
            title="Latencia por Consulta (ms)",
            labels={"index": "Consulta", "latencia_ms": "Latencia (ms)"},
            color="latencia_ms",
            color_continuous_scale="Blues"
        )
        fig_latencia.update_layout(height=300)
        st.plotly_chart(fig_latencia, use_container_width=True)
    
    with col2:
        # Gráfico de precisión y consistencia
        fig_quality = go.Figure()
        fig_quality.add_trace(go.Bar(
            x=df.index,
            y=df["precision"],
            name="Precisión",
            marker_color="blue",
            text=[f"{p*100:.0f}%" for p in df["precision"]],
            textposition="outside"
        ))
        fig_quality.add_trace(go.Bar(
            x=df.index,
            y=df["consistencia"],
            name="Consistencia",
            marker_color="green",
            text=[f"{c*100:.0f}%" for c in df["consistencia"]],
            textposition="outside"
        ))
        fig_quality.update_layout(
            title="Precisión vs Consistencia por Consulta",
            yaxis=dict(range=[0, 1], tickformat=".0%"),
            height=300,
            barmode="group"
        )
        st.plotly_chart(fig_quality, use_container_width=True)

# ============================================================
# FILA 3: TIPOS DE CONSULTA
# ============================================================

if resumen and resumen.get("tipos"):
    st.subheader("📂 Distribución por Tipo de Consulta")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        df_tipos = pd.DataFrame({
            "Tipo": list(resumen["tipos"].keys()),
            "Cantidad": list(resumen["tipos"].values())
        })
        
        fig_pie = px.pie(
            df_tipos,
            values="Cantidad",
            names="Tipo",
            title="Distribución de Tipos"
        )
        fig_pie.update_layout(height=300)
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with col2:
        st.dataframe(
            df_tipos,
            column_config={
                "Tipo": "Tipo de Consulta",
                "Cantidad": "Número de Consultas"
            },
            hide_index=True,
            use_container_width=True
        )

# ============================================================
# FILA 4: ANOMALIAS
# ============================================================

if resumen and resumen.get("anomalias"):
    st.subheader("⚠️ Anomalías Detectadas")
    
    df_anomalias = pd.DataFrame(resumen["anomalias"])
    st.dataframe(
        df_anomalias,
        column_config={
            "tipo": "Tipo",
            "trace_id": "Trace ID",
            "valor": "Valor",
            "descripcion": "Descripción"
        },
        use_container_width=True
    )
else:
    st.success("✅ No se detectaron anomalías en la ejecución")

# ============================================================
# FILA 5: RECOMENDACIONES
# ============================================================

if recomendaciones and recomendaciones.get("recomendaciones"):
    st.subheader("💡 Recomendaciones de Mejora")
    
    # Prioridad a colores
    colores = {
        "CRITICA": "🔴",
        "ALTA": "🟡",
        "MEDIA": "🟠",
        "BAJA": "🟢"
    }
    
    for rec in recomendaciones["recomendaciones"]:
        prioridad = rec["prioridad"]
        emoji = colores.get(prioridad, "🟣")
        
        with st.expander(f"{emoji} [{prioridad}] {rec['titulo']}"):
            st.write(f"**Descripción:** {rec['descripcion']}")
            st.write("**Acciones sugeridas:**")
            for accion in rec["acciones"]:
                st.write(f"- {accion}")

# ============================================================
# FILA 6: TRAZAS RECIENTES
# ============================================================

if trazas:
    with st.expander("📜 Ver Trazas Recientes"):
        df_trazas = pd.DataFrame(trazas)
        
        # Seleccionar columnas relevantes
        columnas = ["trace_id", "timestamp", "tipo", "latencia_ms", "precision", "consistencia", "tokens"]
        columnas_mostrar = [c for c in columnas if c in df_trazas.columns]
        
        st.dataframe(
            df_trazas[columnas_mostrar],
            column_config={
                "trace_id": "Trace ID",
                "timestamp": "Timestamp",
                "tipo": "Tipo",
                "latencia_ms": "Latencia (ms)",
                "precision": "Precisión",
                "consistencia": "Consistencia",
                "tokens": "Tokens"
            },
            use_container_width=True
        )

# ============================================================
# FOOTER
# ============================================================

st.divider()
st.caption("Reglamento Observer - ISY0101 Ingeniería de Soluciones con IA")
st.caption("Autor: Jaime Delgadillo López | Julio 2026")