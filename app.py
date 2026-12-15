import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from scipy import stats

st.set_page_config(
    page_title='LabStat Procesos - UPTOS Clodosbaldo Russián | Lic. Jesús Martín Ruiz González',
    page_icon='🧪',
    layout='wide'
)

st.title('🧪 LabStat Procesos: Estadística Aplicada a Procesos Químicos')
st.markdown(
    '🏛️ **Universidad Politécnica Territorial del Oeste de Sucre "Clodosbaldo Russián" (UPTOS)**  \n'
    '**PNF en Procesos Químicos / Química** | **Unidad Curricular:** Talleres, Seminarios y Laboratorios II (TSL-2)  \n'
    '👨‍🏫 **Autor y Facilitador:** Licenciado Jesús Martín Ruiz González'
)

st.sidebar.header('📂 1. Fuente de Datos del Proceso')
fuente = st.sidebar.radio(
    'Selecciona cómo ingresar los datos:',
    ['Simular Proceso Químico (Ejemplo)', 'Subir archivo Excel / CSV']
)

df = None

if fuente == 'Simular Proceso Químico (Ejemplo)':
    proceso = st.sidebar.selectbox(
        'Elige un proceso de laboratorio/planta:',
        ['pH en Reactor de Neutralización', 'Pureza de Ácido Sulfúrico (%)', 'Caudal en Tubería (L/min)']
    )
    n_datos = st.sidebar.slider('Número de muestras (n):', 20, 200, 100)
    np.random.seed(42)

    if proceso == 'pH en Reactor de Neutralización':
        datos = np.random.normal(loc=7.0, scale=0.25, size=n_datos)
        col_nombre = 'pH'
    elif proceso == 'Pureza de Ácido Sulfúrico (%)':
        datos = np.random.normal(loc=98.2, scale=0.4, size=n_datos)
        col_nombre = 'Pureza (%)'
    else:
        datos = np.random.normal(loc=120.0, scale=5.5, size=n_datos)
        col_nombre = 'Caudal (L/min)'

    df = pd.DataFrame({
        'Muestra': range(1, n_datos + 1),
        'Turno': np.random.choice(['Mañana', 'Tarde', 'Noche'], size=n_datos),
        col_nombre: np.round(datos, 3)
    })
else:
    archivo = st.sidebar.file_uploader('Sube tu hoja de cálculo (.xlsx o .csv)', type=['xlsx', 'csv'])
    if archivo is not None:
        if archivo.name.endswith('.csv'):
            df = pd.read_csv(archivo)
        else:
            df = pd.read_excel(archivo)

st.sidebar.divider()
st.sidebar.info(
    '**© Derechos de Autor**\n\n'
    'Desarrollado por:\n'
    '**Licenciado Jesús Martín Ruiz González**\n\n'
    '🏛️ **UPTOS "Clodosbaldo Russián"**\n'
    '*Software Educativo para Química y Procesos (TSL-2)*'
)

# Pestañas principales con nombres cortos para verse completas en PC y celular
tab_guia, tab1, tab2, tab3 = st.tabs([
    '📖 Guía y Teoría',
    '📊 U1: Frecuencias',
    '🎯 U2: Tendencia y Dispersión',
    '📈 U3: Control (CEP)'
])

# ==========================================
# PESTAÑA 0: GUÍA TEÓRICA, PRÁCTICA Y EVALUACIÓN
# ==========================================
with tab_guia:
    st.subheader('Manual Teórico-Práctico del Estudiante (TSL-2)')
    st.markdown(
        'Bienvenido a **LabStat Procesos**, herramienta académica desarrollada para los estudiantes de la '
        '**Universidad Politécnica Territorial del Oeste de Sucre "Clodosbaldo Russián" (UPTOS)** por el **Licenciado Jesús Martín Ruiz González**.'
    )

    with st.expander('📘 1. Glosario Químico-Estadístico (Conceptos Fundamentales)', expanded=True):
        st.markdown('''
        #### 🔹 Unidad 1: Organización de Datos
        * **Variable Cualitativa (Categórica):** Describe una cualidad o categoría no numérica del proceso. *Ejemplo químico:* Turno de operación (Mañana, Tarde, Noche), tipo de catalizador o estado de una muestra (Aprobada / Rechazada).
        * **Variable Cuantitativa (Numérica):** Es una medición que arroja un valor numérico continuo o discreto. *Ejemplo químico:* pH de una solución, concentración molar ($M$), temperatura de reacción ($^\circ\text{C}$) o caudal ($L/\text{min}$).
        * **Regla de Sturges ($k$):** Fórmula ($k = 1 + 3.322 \log_{10} n$) que determina el número óptimo de intervalos de clase para agrupar datos continuos y construir un histograma equilibrado.

        #### 🔹 Unidad 2: Medidas de Tendencia Central, Orden y Dispersión
        * **Media Aritmética ($\bar{X}$):** Promedio tradicional de las mediciones. Representa el valor esperado cuando el proceso es estable, pero **es muy sensible a errores gruesos o valores atípicos (outliers)**.
        * **Mediana ($Me$):** Valor central que divide los datos ordenados en dos mitades iguales (50% abajo y 50% arriba). *En química:* Si ocurrió un error de medición puntual (ej. derrame en titulación), **la mediana ignora ese extremo** y refleja mejor la realidad del proceso.
        * **Moda ($Mo$):** Valor que aparece con mayor frecuencia en el conjunto de datos.
        * **Cuartiles ($Q_1, Q_2, Q_3$) y Percentiles ($P$):** Dividen la muestra ordenada en partes porcentuales. El **Rango Intercuartílico ($RIC = Q_3 - Q_1$)** mide la dispersión del 50% central de los datos y es la base del Diagrama de Caja y Bigotes (*Boxplot*).
        * **Desviación Estándar ($s$) y Varianza ($s^2$):** Miden qué tanto se dispersan las lecturas alrededor de la media. A menor desviación estándar, mayor es la **precisión (repetibilidad)** del método analítico o equipo.
        * **Coeficiente de Variación ($CV\%$):** Relación porcentual entre la desviación estándar y la media ($CV\% = \frac{s}{\bar{X}} \times 100$). Permite comparar la precisión entre variables con distintas unidades. *(Criterio práctico: si $CV\% > 15\%$, existe alta dispersión o datos atípicos).*

        #### 🔹 Unidad 3: Control Estadístico de Procesos - CEP (Ref. D. Montgomery)
        * **Proceso Bajo Control Estadístico:** Cuando la variabilidad del proceso responde únicamente a causas naturales y todos los subgrupos se mantienen dentro del **Límite Inferior de Control ($LCI$)** y el **Límite Superior de Control ($LCS$)**.
        * **Cartas $\bar{X} - R$ (Por Variables):** Monitorean variables continuas en subgrupos de tamaño $n$. La **Carta $\bar{X}$** vigila el centrado del promedio; la **Carta $R$** vigila la estabilidad o dispersión interna de cada lote.
        * **Gráfico $p$ (Por Atributos):** Evalúa la fracción o proporción de unidades defectuosas por lote inspeccionado.
        ''')

    with st.expander('🔬 2. Guía de Diagnóstico Químico: ¿Cómo interpretar los Gráficos de Control?', expanded=False):
        st.markdown('''
        Cuando analices un proceso en la **Pestaña U3 (Control CEP)**, utiliza esta tabla de diagnóstico para explicar qué está ocurriendo físicamente en el laboratorio o en la planta química:
        ''')
        diag_df = pd.DataFrame({
            'Señal Observada en el Gráfico': [
                '1. Punto fuera de límites en Carta X-barra, pero Carta R normal',
                '2. Punto fuera de límites en Carta R (Rangos)',
                '3. Tendencia sostenida (6 o más puntos seguidos subiendo o bajando)',
                '4. Punto por encima de LCS en Gráfico p (Atributos)'
            ],
            '¿Qué significa estadísticamente?': [
                'El proceso perdió el centrado (el promedio se desplazó), pero la dispersión interna sigue estable.',
                'Aumentó la variabilidad interna; las mediciones dentro de un mismo lote son muy desiguales.',
                'Deriva progresiva del proceso (aún no sale de límites, pero va camino al descontrol).',
                'Aumento anormal en la proporción o porcentaje de unidades defectuosas del lote.'
            ],
            'Posibles Causas Químicas u Operativas': [
                'Cambio de lote de reactivo/materia prima, descalibración repentina de un sensor (pH-metro/termopar) o ajuste erróneo de una válvula.',
                'Agitación deficiente en el reactor, fluctuaciones de presión/voltaje o desgaste mecánico en bomba dosificadora.',
                'Envenenamiento o desgaste progresivo de un catalizador, ensuciamiento (fouling) en intercambiador de calor o evaporación de solvente.',
                'Falla en la etapa de envasado/sellado, contaminación cruzada del lote o temperatura fuera de especificación.'
            ]
        })
        st.table(diag_df)

    with st.expander('🛠️ 3. Instructivo de Práctica Autónoma (Actividad sin el Facilitador)', expanded=False):
        st.markdown('''
        Sigue estas instrucciones paso a paso cuando realices la práctica asignada de forma independiente:

        1. **Carga de Datos:** Abre el menú lateral izquierdo (tocando `>>` si estás en teléfono), selecciona **"Subir archivo Excel / CSV"** y carga la hoja de cálculo asignada por el profesor (o los datos experimentales de tu equipo).
        2. **Actividad 1 — Organización (Pestaña U1: Frecuencias):**
           * Analiza una variable **cualitativa** (ej. `Turno`) y una **cuantitativa** (ej. `pH_Solucion`).
           * Toma captura de la tabla de frecuencias y del histograma. Explica brevemente cuántas clases generó la Regla de Sturges y dónde se concentra la mayor frecuencia.
        3. **Actividad 2 — Detección de Errores (Pestaña U2: Tendencia y Dispersión):**
           * Selecciona la variable `pH_Solucion`, revisa las tarjetas métricas y lee el **Diagnóstico del Sistema**.
           * Observa el **Boxplot**, identifica si existen valores atípicos (*outliers*) fuera de los bigotes y justifica con criterio químico cuál medida es más representativa aquí: **¿la Media o la Mediana?**
        4. **Actividad 3 — Monitoreo de Planta (Pestaña U3: Control CEP):**
           * Selecciona la variable `Temperatura_C` con tamaño de subgrupo `n = 5`.
           * Revisa las **Cartas $\bar{X}$ y $R$**, identifica qué lote o subgrupo se salió de los límites de control ($LCS / LCI$) y apóyate en la **Guía de Diagnóstico Químico** (Sección 2) para proponer dos causas operativas o químicas que expliquen esa falla.
        5. **Entrega:** Compila tus capturas junto con tus análisis técnicos en un informe breve identificando a los integrantes del equipo.
        ''')

    with st.expander('🏆 4. Rúbrica de Evaluación del Taller e Informe (Escala: 20 pts)', expanded=False):
        rubrica_df = pd.DataFrame({
            'Criterio a Evaluar': [
                '1. Gestión y Clasificación de Datos',
                '2. Interpretación de Tendencia y Dispersión',
                '3. Diagnóstico de Control Estadístico (CEP)',
                '4. Toma de Decisiones y Vinculación Química'
            ],
            'Puntaje': ['4 pts', '5 pts', '6 pts', '5 pts'],
            'Indicador de Logro Esperado': [
                'Carga correctamente la base de datos, diferencia variables cualitativas de cuantitativas y explica el agrupamiento (Sturges).',
                'Decide con criterio químico entre Media y Mediana según el CV% e identifica correctamente valores atípicos en el Boxplot.',
                'Interpreta las Cartas X-barra y R (o Gráfico p), detecta puntos fuera de control y plantea causas químicas/operativas coherentes.',
                'Redacta conclusiones y acciones correctivas aplicables al proceso químico o Proyecto Sociointegrador, con capturas nítidas.'
            ]
        })
        st.table(rubrica_df)

# ==========================================
# CONTENIDO DE LAS UNIDADES (REQUIERE DATOS)
# ==========================================
if df is not None:
    cols_num = df.select_dtypes(include=[np.number]).columns.tolist()
    cols_cat = df.select_dtypes(exclude=[np.number]).columns.tolist()

    # ==========================================
    # UNIDAD 1: ORGANIZACIÓN Y FRECUENCIAS
    # ==========================================
    with tab1:
        with st.expander('👀 Ver tabla de datos crudos', expanded=False):
            st.dataframe(df, use_container_width=True, hide_index=True)

        st.subheader('Organización y Presentación de Datos')
        tipo_var = st.radio(
            'Tipo de variable a analizar:',
            ['Cuantitativa (Numérica)', 'Cualitativa (Categórica)'],
            horizontal=True
        )

        if tipo_var == 'Cuantitativa (Numérica)' and cols_num:
            idx_defecto = len(cols_num) - 1
            var_sel = st.selectbox('Selecciona la variable cuantitativa:', cols_num, index=idx_defecto, key='u1_num')
            serie = df[var_sel].dropna()

            k = int(np.ceil(1 + 3.322 * np.log10(len(serie))))
            conteos, bordes = np.histogram(serie, bins=k)

            intervalos = [f'[{bordes[i]:.2f} - {bordes[i+1]:.2f})' for i in range(len(conteos))]
            marcas = [(bordes[i] + bordes[i+1])/2 for i in range(len(conteos))]

            tabla_frec = pd.DataFrame({
                'Clase': range(1, k + 1),
                'Intervalo de Clase': intervalos,
                'Marca de Clase (Xi)': np.round(marcas, 3),
                'Frecuencia Absoluta (fi)': conteos,
                'Frecuencia Relativa (hi %)': np.round((conteos / len(serie)) * 100, 2),
                'Frecuencia Acumulada (Fi)': np.cumsum(conteos)
            })

            st.markdown(f'**Tabla de Distribución de Frecuencias (Regla de Sturges: k = {k} clases)**')
            st.dataframe(tabla_frec, use_container_width=True, hide_index=True)

            st.divider()
            fig_hist = px.histogram(
                df, x=var_sel, nbins=k,
                title=f'Histograma de {var_sel}<br><sub>UPTOS "Clodosbaldo Russián" | Lic. Jesús Martín Ruiz González</sub>',
                color_discrete_sequence=['#0083B8']
            )
            fig_hist.update_layout(bargap=0.05)
            st.plotly_chart(fig_hist, use_container_width=True)

        elif tipo_var == 'Cualitativa (Categórica)':
            if cols_cat:
                var_cat = st.selectbox('Selecciona la variable cualitativa:', cols_cat)
                frec_cat = df[var_cat].value_counts().reset_index()
                frec_cat.columns = [var_cat, 'Frecuencia Absoluta']
                frec_cat['Frecuencia Relativa (%)'] = np.round((frec_cat['Frecuencia Absoluta'] / len(df)) * 100, 2)

                st.markdown(f'**Tabla de Frecuencias por {var_cat}**')
                st.dataframe(frec_cat, use_container_width=True, hide_index=True)

                st.divider()
                fig_bar = px.bar(
                    frec_cat, x=var_cat, y='Frecuencia Absoluta',
                    title=f'Distribución por {var_cat}<br><sub>UPTOS "Clodosbaldo Russián" | Lic. Jesús Martín Ruiz González</sub>', color=var_cat
                )
                st.plotly_chart(fig_bar, use_container_width=True)
            else:
                st.info('No se detectaron columnas cualitativas en este conjunto de datos.')

    # ==========================================
    # UNIDAD 2: TENDENCIA CENTRAL, ORDEN Y DISPERSIÓN
    # ==========================================
    with tab2:
        st.subheader('Medidas de Tendencia Central, Orden y Dispersión')
        if cols_num:
            idx_defecto_u2 = len(cols_num) - 1
            var_u2 = st.selectbox('Selecciona la variable a evaluar:', cols_num, index=idx_defecto_u2, key='u2_num')
            datos_u2 = df[var_u2].dropna().to_numpy(dtype=float, copy=True)

            st.markdown('#### 🧪 Laboratorio Interactivo: ¿Qué pasa si ocurre un error de medición?')
            inyectar = st.checkbox('Activar simulador de dato atípico (Outlier)')
            if inyectar:
                valor_anomalo = st.slider(
                    f'Ajusta el valor del dato anómalo para {var_u2}:',
                    float(np.min(datos_u2) * 0.5),
                    float(np.max(datos_u2) * 1.5),
                    float(np.max(datos_u2) * 1.3)
                )
                datos_u2 = np.append(datos_u2, valor_anomalo)
                st.caption('⚠️ Observa cómo cambia la Media frente a la Mediana y el Coeficiente de Variación al mover el deslizador.')

            media = np.mean(datos_u2)
            mediana = np.median(datos_u2)
            moda_res = stats.mode(datos_u2, keepdims=True)
            moda = moda_res.mode[0]
            varianza = np.var(datos_u2, ddof=1)
            desv_std = np.std(datos_u2, ddof=1)
            cv = (desv_std / media) * 100 if media != 0 else 0

            m1, m2, m3, m4, m5, m6 = st.columns(6)
            m1.metric('Media', f'{media:.3f}')
            m2.metric('Mediana', f'{mediana:.3f}')
            m3.metric('Moda', f'{moda:.3f}')
            m4.metric('Varianza', f'{varianza:.4f}')
            m5.metric('Desv. Estándar', f'{desv_std:.3f}')
            m6.metric('Coef. Variación', f'{cv:.2f}%')

            if cv > 15:
                st.warning(f'💡 **Diagnóstico del Sistema:** El Coeficiente de Variación es alto ({cv:.2f}% > 15%). Esto indica alta dispersión o presencia de datos atípicos en el proceso. Bajo estas condiciones, **la Mediana ({mediana:.3f}) es más representativa que la Media ({media:.3f})**.')
            else:
                st.success(f'✅ **Diagnóstico del Sistema:** El Coeficiente de Variación es bajo ({cv:.2f}% ≤ 15%). El proceso muestra buena repetibilidad y **la Media ({media:.3f}) es un indicador confiable**.')

            st.divider()

            col_izq, col_der = st.columns([1, 1.3])
            with col_izq:
                st.markdown('#### 📏 Explorador de Medidas de Orden')
                percentil_sel = st.slider('Selecciona un Percentil (P):', 1, 99, 75)
                val_percentil = np.percentile(datos_u2, percentil_sel)
                st.info(f'**Percentil {percentil_sel} (P{percentil_sel}):** `{val_percentil:.3f}`\n\n*Interpretación:* El {percentil_sel}% de las mediciones del proceso son menores o iguales a {val_percentil:.3f}.')

                q1, q2, q3 = np.percentile(datos_u2, [25, 50, 75])
                st.write(f'- **Cuartil 1 (Q1 / P25):** `{q1:.3f}`')
                st.write(f'- **Cuartil 2 (Q2 / Mediana):** `{q2:.3f}`')
                st.write(f'- **Cuartil 3 (Q3 / P75):** `{q3:.3f}`')
                st.write(f'- **Rango Intercuartílico (RIC):** `{(q3 - q1):.3f}`')

            with col_der:
                fig_box = px.box(
                    y=datos_u2, points='all',
                    title=f'Boxplot - {var_u2}<br><sub>UPTOS "Clodosbaldo Russián" | Lic. Jesús Martín Ruiz González</sub>',
                    labels={'y': var_u2}
                )
                fig_box.add_hline(y=media, line_dash='dash', line_color='red', annotation_text=f'Media: {media:.2f}')
                st.plotly_chart(fig_box, use_container_width=True)

    # ==========================================
    # UNIDAD 3: CONTROL ESTADÍSTICO DE PROCESOS (CEP)
    # ==========================================
    with tab3:
        st.subheader('Control Estadístico de Procesos (Ref: D. Montgomery)')
        tipo_cep = st.radio(
            'Selecciona el tipo de Gráfico de Control:',
            ['Por Variables (Gráficos X-barra y R)', 'Por Atributos (Gráfico p - Proporción de Defectuosos)'],
            horizontal=True
        )

        constantes_montgomery = {
            2: {'A2': 1.880, 'D3': 0.000, 'D4': 3.267},
            3: {'A2': 1.023, 'D3': 0.000, 'D4': 2.574},
            4: {'A2': 0.729, 'D3': 0.000, 'D4': 2.282},
            5: {'A2': 0.577, 'D3': 0.000, 'D4': 2.114},
            6: {'A2': 0.483, 'D3': 0.000, 'D4': 2.004},
            7: {'A2': 0.419, 'D3': 0.076, 'D4': 1.924},
            8: {'A2': 0.373, 'D3': 0.136, 'D4': 1.864},
            9: {'A2': 0.337, 'D3': 0.184, 'D4': 1.816},
            10: {'A2': 0.308, 'D3': 0.223, 'D4': 1.777}
        }

        if tipo_cep == 'Por Variables (Gráficos X-barra y R)' and cols_num:
            c_cfg1, c_cfg2, c_cfg3 = st.columns([1.5, 1, 1.5])
            with c_cfg1:
                idx_defecto_u3 = len(cols_num) - 1
                var_u3 = st.selectbox('Variable del proceso a monitorear:', cols_num, index=idx_defecto_u3, key='u3_num')
            with c_cfg2:
                n_subgrupo = st.selectbox('Tamaño de subgrupo (n):', list(constantes_montgomery.keys()), index=3)
            with c_cfg3:
                simular_falla = st.checkbox('🔥 Simular falla/desajuste en los últimos lotes')

            serie_u3 = df[var_u3].dropna().to_numpy(dtype=float, copy=True)
            n_lotes = len(serie_u3) // n_subgrupo

            if n_lotes < 3:
                st.warning('⚠️ Se necesitan al menos 3 subgrupos completos para construir el gráfico de control. Aumenta el número de muestras (n) en la barra lateral.')
            else:
                datos_recortados = serie_u3[:n_lotes * n_subgrupo].reshape(n_lotes, n_subgrupo).copy()

                if simular_falla:
                    desviacion = float(np.std(serie_u3) * 2.5)
                    datos_recortados[-2:] = datos_recortados[-2:] + desviacion

                medias_sub = np.mean(datos_recortados, axis=1)
                rangos_sub = np.ptp(datos_recortados, axis=1)

                x_doble_barra = np.mean(medias_sub)
                r_barra = np.mean(rangos_sub)

                A2 = constantes_montgomery[n_subgrupo]['A2']
                D3 = constantes_montgomery[n_subgrupo]['D3']
                D4 = constantes_montgomery[n_subgrupo]['D4']

                lcs_x = x_doble_barra + A2 * r_barra
                lci_x = x_doble_barra - A2 * r_barra

                lcs_r = D4 * r_barra
                lci_r = D3 * r_barra

                lotes_idx = np.arange(1, n_lotes + 1)
                fuera_x = (medias_sub > lcs_x) | (medias_sub < lci_x)
                fuera_r = (rangos_sub > lcs_r) | (rangos_sub < lci_r)

                if np.any(fuera_x) or np.any(fuera_r):
                    st.error(f'🚨 **ALERTA DE PROCESO FUERA DE CONTROL:** Se detectaron **{np.sum(fuera_x)} subgrupo(s)** fuera de los límites en la Carta X-barra y **{np.sum(fuera_r)}** en la Carta R. Se requiere acción correctiva (consulta la Guía de Diagnóstico Químico en la Pestaña 0).')
                else:
                    st.success('✅ **PROCESO BAJO CONTROL ESTADÍSTICO:** Todos los subgrupos operan dentro de los límites naturales de variación (LCS y LCI).')

                st.caption(f'Constantes de Montgomery aplicadas para n = {n_subgrupo}: **A2 = {A2}** | **D3 = {D3}** | **D4 = {D4}**')

                fig_x = go.Figure()
                fig_x.add_trace(go.Scatter(x=lotes_idx, y=medias_sub, mode='lines+markers', name='Media Subgrupo', line=dict(color='#0083B8')))
                if np.any(fuera_x):
                    fig_x.add_trace(go.Scatter(
                        x=lotes_idx[fuera_x], y=medias_sub[fuera_x], mode='markers',
                        name='Fuera de Control', marker=dict(color='red', size=12, symbol='x')
                    ))
                fig_x.add_hline(y=lcs_x, line_dash='dash', line_color='red', annotation_text=f'LCS: {lcs_x:.3f}')
                fig_x.add_hline(y=x_doble_barra, line_dash='solid', line_color='green', annotation_text=f'LC: {x_doble_barra:.3f}')
                fig_x.add_hline(y=lci_x, line_dash='dash', line_color='red', annotation_text=f'LCI: {lci_x:.3f}')
                fig_x.update_layout(title=f'Carta de Control de Medias (X-barra) - {var_u3}<br><sub>UPTOS "Clodosbaldo Russián" | Lic. Jesús Martín Ruiz González</sub>', xaxis_title='Número de Subgrupo / Lote', yaxis_title=f'Media de {var_u3}')
                st.plotly_chart(fig_x, use_container_width=True)

                fig_r = go.Figure()
                fig_r.add_trace(go.Scatter(x=lotes_idx, y=rangos_sub, mode='lines+markers', name='Rango Subgrupo (R)', line=dict(color='#FF8C00')))
                if np.any(fuera_r):
                    fig_r.add_trace(go.Scatter(
                        x=lotes_idx[fuera_r], y=rangos_sub[fuera_r], mode='markers',
                        name='Fuera de Control', marker=dict(color='red', size=12, symbol='x')
                    ))
                fig_r.add_hline(y=lcs_r, line_dash='dash', line_color='red', annotation_text=f'LCS: {lcs_r:.3f}')
                fig_r.add_hline(y=r_barra, line_dash='solid', line_color='green', annotation_text=f'LC: {r_barra:.3f}')
                fig_r.add_hline(y=lci_r, line_dash='dash', line_color='red', annotation_text=f'LCI: {lci_r:.3f}')
                fig_r.update_layout(title=f'Carta de Control de Rangos (R) - {var_u3}<br><sub>UPTOS "Clodosbaldo Russián" | Lic. Jesús Martín Ruiz González</sub>', xaxis_title='Número de Subgrupo / Lote', yaxis_title='Rango (R)')
                st.plotly_chart(fig_r, use_container_width=True)

        elif tipo_cep == 'Por Atributos (Gráfico p - Proporción de Defectuosos)':
            st.markdown('#### Simulador de Inspección de Lotes Químicos / Envases (Gráfico p)')
            col_p1, col_p2 = st.columns(2)
            with col_p1:
                n_inspeccion = st.number_input('Tamaño de muestra inspeccionada por lote (n):', min_value=20, max_value=500, value=100, step=10)
            with col_p2:
                p_base = st.slider('Tasa promedio histórica de defectos (%):', 1.0, 20.0, 5.0) / 100.0

            np.random.seed(10)
            m_lotes = 20
            defectuosos = np.random.binomial(n=n_inspeccion, p=p_base, size=m_lotes)
            defectuosos[14] = int(n_inspeccion * min(p_base * 3.2, 0.95))

            p_i = defectuosos / n_inspeccion
            p_barra = np.mean(p_i)
            sigma_p = np.sqrt((p_barra * (1 - p_barra)) / n_inspeccion)

            lcs_p = min(1.0, p_barra + 3 * sigma_p)
            lci_p = max(0.0, p_barra - 3 * sigma_p)

            lotes_p = np.arange(1, m_lotes + 1)
            fuera_p = (p_i > lcs_p) | (p_i < lci_p)

            fig_p = go.Figure()
            fig_p.add_trace(go.Scatter(x=lotes_p, y=p_i, mode='lines+markers', name='Proporción Defectuosa'))
            fig_p.add_trace(go.Scatter(x=lotes_p[fuera_p], y=p_i[fuera_p], mode='markers', name='Lote Fuera de Control', marker=dict(color='red', size=12, symbol='x')))
            fig_p.add_hline(y=lcs_p, line_dash='dash', line_color='red', annotation_text=f'LCS: {lcs_p:.3f}')
            fig_p.add_hline(y=p_barra, line_dash='solid', line_color='green', annotation_text=f'LC: {p_barra:.3f}')
            fig_p.add_hline(y=lci_p, line_dash='dash', line_color='red', annotation_text=f'LCI: {lci_p:.3f}')
            fig_p.update_layout(title='Carta de Control por Atributos (Gráfico p)<br><sub>UPTOS "Clodosbaldo Russián" | Lic. Jesús Martín Ruiz González</sub>', xaxis_title='Lote Inspeccionado', yaxis_title='Fracción Defectuosa (p)')
            st.plotly_chart(fig_p, use_container_width=True)

else:
    with tab1:
        st.info('👈 Sube un archivo Excel o CSV en el panel izquierdo (o activa la simulación) para comenzar.')
    with tab2:
        st.info('👈 Sube un archivo Excel o CSV en el panel izquierdo (o activa la simulación) para comenzar.')
    with tab3:
        st.info('👈 Sube un archivo Excel o CSV en el panel izquierdo (o activa la simulación) para comenzar.')

st.divider()
st.caption('© 2026 LabStat Procesos | 🏛️ **Universidad Politécnica Territorial del Oeste de Sucre "Clodosbaldo Russián" (UPTOS)** | Autoría y Diseño Pedagógico: **Licenciado Jesús Martín Ruiz González**')
