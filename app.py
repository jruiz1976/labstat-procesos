import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from scipy import stats

# Configuración general
st.set_page_config(
    page_title="LabStat Procesos - Lic. Jesús Martín Ruiz González", 
    page_icon="🧪", 
    layout="wide"
)

# --- ENCABEZADO CON AUTORÍA ---
st.title("🧪 LabStat Procesos: Estadística Aplicada a Procesos Químicos")
st.markdown(
    "**Unidad Curricular:** Talleres, Seminarios y Laboratorios II (TSL-2) | **Módulo 1**  \n"
    "👨‍🏫 **Autor y Facilitador:** Licenciado Jesús Martín Ruiz González"
)

# --- BARRA LATERAL: CARGA O SIMULACIÓN DE DATOS ---
st.sidebar.header("📂 1. Fuente de Datos del Proceso")
fuente = st.sidebar.radio(
    "Selecciona cómo ingresar los datos:",
    ["Simular Proceso Químico (Ejemplo)", "Subir archivo Excel / CSV"]
)

df = None

if fuente == "Simular Proceso Químico (Ejemplo)":
    proceso = st.sidebar.selectbox(
        "Elige un proceso de laboratorio/planta:",
        ["pH en Reactor de Neutralización", "Pureza de Ácido Sulfúrico (%)", "Caudal en Tubería (L/min)"]
    )
    n_datos = st.sidebar.slider("Número de muestras (n):", 20, 200, 100)
    np.random.seed(42)
    
    if proceso == "pH en Reactor de Neutralización":
        datos = np.random.normal(loc=7.0, scale=0.25, size=n_datos)
        col_nombre = "pH"
    elif proceso == "Pureza de Ácido Sulfúrico (%)":
        datos = np.random.normal(loc=98.2, scale=0.4, size=n_datos)
        col_nombre = "Pureza (%)"
    else:
        datos = np.random.normal(loc=120.0, scale=5.5, size=n_datos)
        col_nombre = "Caudal (L/min)"
        
    df = pd.DataFrame({
        "Muestra": range(1, n_datos + 1),
        "Turno": np.random.choice(["Mañana", "Tarde", "Noche"], size=n_datos),
        col_nombre: np.round(datos, 3)
    })
else:
    archivo = st.sidebar.file_uploader("Sube tu hoja de cálculo (.xlsx o .csv)", type=["xlsx", "csv"])
    if archivo is not None:
        if archivo.name.endswith('.csv'):
            df = pd.read_csv(archivo)
        else:
            df = pd.read_excel(archivo)

# --- CRÉDITO DE AUTOR EN BARRA LATERAL ---
st.sidebar.divider()
st.sidebar.info(
    "**© Derechos de Autor**\n\n"
    "Desarrollado por:\n"
    "**Licenciado Jesús Martín Ruiz González**\n\n"
    "*Software Educativo para Química y Procesos (TSL-2)*"
)

# --- CUERPO PRINCIPAL ---
if df is not None:
    with st.expander("👀 Ver tabla de datos crudos", expanded=False):
        st.dataframe(df, use_container_width=True)

    cols_num = df.select_dtypes(include=[np.number]).columns.tolist()
    cols_cat = df.select_dtypes(exclude=[np.number]).columns.tolist()

    # Pestañas del programa TSL-2
    tab1, tab2, tab3 = st.tabs([
        "📊 Unidad 1: Organización y Frecuencias", 
        "🎯 Unidad 2: Tendencia Central, Orden y Dispersión",
        "📈 Unidad 3: Control Estadístico de Procesos (CEP)"
    ])

    # ==========================================
    # UNIDAD 1: ORGANIZACIÓN Y FRECUENCIAS
    # ==========================================
    with tab1:
        st.subheader("Organización y Presentación de Datos")
        tipo_var = st.radio(
            "Tipo de variable a analizar:", 
            ["Cuantitativa (Numérica)", "Cualitativa (Categórica)"], 
            horizontal=True
        )
        
        if tipo_var == "Cuantitativa (Numérica)" and cols_num:
            idx_defecto = len(cols_num) - 1
            var_sel = st.selectbox("Selecciona la variable cuantitativa:", cols_num, index=idx_defecto, key="u1_num")
            serie = df[var_sel].dropna()
            
            k = int(np.ceil(1 + 3.322 * np.log10(len(serie))))
            conteos, bordes = np.histogram(serie, bins=k)
            
            intervalos = [f"[{bordes[i]:.2f} - {bordes[i+1]:.2f})" for i in range(len(conteos))]
            marcas = [(bordes[i] + bordes[i+1])/2 for i in range(len(conteos))]
            
            tabla_frec = pd.DataFrame({
                "Intervalo de Clase": intervalos,
                "Marca de Clase (Xi)": np.round(marcas, 3),
                "Frecuencia Absoluta (fi)": conteos,
                "Frecuencia Relativa (hi %)": np.round((conteos / len(serie)) * 100, 2),
                "Frecuencia Acumulada (Fi)": np.cumsum(conteos)
            })
            
            col1, col2 = st.columns([1.2, 1])
            with col1:
                st.markdown(f"**Tabla de Distribución de Frecuencias (Regla de Sturges: k = {k} clases)**")
                st.dataframe(tabla_frec, use_container_width=True)
            with col2:
                fig_hist = px.histogram(
                    df, x=var_sel, nbins=k, 
                    title=f"Histograma de {var_sel} | Lic. Jesús Martín Ruiz González", 
                    color_discrete_sequence=["#0083B8"]
                )
                fig_hist.update_layout(bargap=0.05)
                st.plotly_chart(fig_hist, use_container_width=True)
                
        elif tipo_var == "Cualitativa (Categórica)":
            if cols_cat:
                var_cat = st.selectbox("Selecciona la variable cualitativa:", cols_cat)
                frec_cat = df[var_cat].value_counts().reset_index()
                frec_cat.columns = [var_cat, "Frecuencia Absoluta"]
                frec_cat["Frecuencia Relativa (%)"] = np.round((frec_cat["Frecuencia Absoluta"] / len(df)) * 100, 2)
                
                c1, c2 = st.columns(2)
                with c1:
                    st.markdown(f"**Tabla de Frecuencias por {var_cat}**")
                    st.dataframe(frec_cat, use_container_width=True)
                with c2:
                    fig_bar = px.bar(
                        frec_cat, x=var_cat, y="Frecuencia Absoluta", 
                        title=f"Distribución por {var_cat} | Lic. Jesús Martín Ruiz González", color=var_cat
                    )
                    st.plotly_chart(fig_bar, use_container_width=True)
            else:
                st.info("No se detectaron columnas cualitativas en este conjunto de datos.")

    # ==========================================
    # UNIDAD 2: TENDENCIA CENTRAL, ORDEN Y DISPERSIÓN
    # ==========================================
    with tab2:
        st.subheader("Medidas de Tendencia Central, Orden y Dispersión")
        if cols_num:
            idx_defecto_u2 = len(cols_num) - 1
            var_u2 = st.selectbox("Selecciona la variable a evaluar:", cols_num, index=idx_defecto_u2, key="u2_num")
            datos_u2 = df[var_u2].dropna().values

            st.markdown("#### 🧪 Laboratorio Interactivo: ¿Qué pasa si ocurre un error de medición?")
            inyectar = st.checkbox("Activar simulador de dato atípico (Outlier)")
            if inyectar:
                valor_anomalo = st.slider(
                    f"Ajusta el valor del dato anómalo para {var_u2}:",
                    float(np.min(datos_u2) * 0.5),
                    float(np.max(datos_u2) * 1.5),
                    float(np.max(datos_u2) * 1.3)
                )
                datos_u2 = np.append(datos_u2, valor_anomalo)
                st.caption("⚠️ Observa cómo cambia la Media frente a la Mediana y el Coeficiente de Variación al mover el deslizador.")

            media = np.mean(datos_u2)
            mediana = np.median(datos_u2)
            moda_res = stats.mode(datos_u2, keepdims=True)
            moda = moda_res.mode[0]
            varianza = np.var(datos_u2, ddof=1)
            desv_std = np.std(datos_u2, ddof=1)
            cv = (desv_std / media) * 100 if media != 0 else 0

            m1, m2, m3, m4, m5, m6 = st.columns(6)
            m1.metric("Media (X̄)", f"{media:.3f}")
            m2.metric("Mediana (Me)", f"{mediana:.3f}")
            m3.metric("Moda (Mo)", f"{moda:.3f}")
            m4.metric("Varianza (s²)", f"{varianza:.4f}")
            m5.metric("Desv. Estándar (s)", f"{desv_std:.3f}")
            m6.metric("Coef. Variación", f"{cv:.2f}%")

            if cv > 15:
                st.warning(f"💡 **Diagnóstico del Sistema:** El Coeficiente de Variación es alto ({cv:.2f}% > 15%). Esto indica alta dispersión o presencia de datos atípicos en el proceso. Bajo estas condiciones, **la Mediana ({mediana:.3f}) es más representativa que la Media ({media:.3f})**.")
            else:
                st.success(f"✅ **Diagnóstico del Sistema:** El Coeficiente de Variación es bajo ({cv:.2f}% ≤ 15%). El proceso muestra buena repetibilidad y **la Media ({media:.3f}) es un indicador confiable**.")

            st.divider()

            col_izq, col_der = st.columns([1, 1.3])
            with col_izq:
                st.markdown("#### 📏 Explorador de Medidas de Orden")
                percentil_sel = st.slider("Selecciona un Percentil (P):", 1, 99, 75)
                val_percentil = np.percentile(datos_u2, percentil_sel)
                st.info(f"**Percentil {percentil_sel} ($P_{{{percentil_sel}}}$):** `{val_percentil:.3f}`\n\n*Interpretación:* El {percentil_sel}% de las mediciones del proceso son menores o iguales a {val_percentil:.3f}.")
                
                q1, q2, q3 = np.percentile(datos_u2, [25, 50, 75])
                st.write(f"- **Cuartil 1 ($Q_1$ / $P_{{25}}$):** `{q1:.3f}`")
                st.write(f"- **Cuartil 2 ($Q_2$ / Mediana):** `{q2:.3f}`")
                st.write(f"- **Cuartil 3 ($Q_3$ / $P_{{75}}$):** `{q3:.3f}`")
                st.write(f"- **Rango Intercuartílico ($RIC$):** `{(q3 - q1):.3f}`")

            with col_der:
                fig_box = px.box(
                    y=datos_u2, points="all", 
                    title=f"Boxplot - {var_u2} | Lic. Jesús Martín Ruiz González", 
                    labels={"y": var_u2}
                )
                fig_box.add_hline(y=media, line_dash="dash", line_color="red", annotation_text=f"Media: {media:.2f}")
                st.plotly_chart(fig_box, use_container_width=True)

    # ==========================================
    # UNIDAD 3: CONTROL ESTADÍSTICO DE PROCESOS (CEP)
