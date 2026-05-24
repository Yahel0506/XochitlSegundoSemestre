import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Dashboard Escolar",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Dashboard de Calificaciones")
st.write("Panel interactivo para analizar el rendimiento de un grupo usando Python, Pandas y Streamlit.")

# -----------------------------
# Datos de ejemplo
# -----------------------------

data = {
    "Alumno": [
        "Aldo Durán",
        "Santiago Guerrero",
        "Sebastián Guerrero",
        "Matzoa López",
        "Angel López",
    ],
    "Programación": [9, 8, 10, 7, 9],
    "Cultura Digital": [8, 9, 7, 8, 10],
    "Lengua": [10, 8, 9, 7, 9],
    "Matemáticas": [7, 8, 9, 6, 9]
}

df = pd.DataFrame(data)

materias = ["Programación", "Cultura Digital", "Lengua", "Matemáticas"]

# Calcular promedio por alumno
df["Promedio"] = df[materias].mean(axis=1).round(2)

# Estado automático
df["Estado"] = df["Promedio"].apply(
    lambda promedio: "Aprobado ✅" if promedio >= 7 else "En riesgo ⚠️"
)

# -----------------------------
# Barra lateral
# -----------------------------

st.sidebar.header("Filtros")

materia_seleccionada = st.sidebar.selectbox(
    "Selecciona una materia:",
    materias
)

promedio_minimo = st.sidebar.slider(
    "Promedio mínimo:",
    min_value=0.0,
    max_value=10.0,
    value=0.0,
    step=0.5
)

df_filtrado = df[df["Promedio"] >= promedio_minimo]

# -----------------------------
# Métricas principales
# -----------------------------

promedio_general = df["Promedio"].mean().round(2)
mejor_alumno = df.loc[df["Promedio"].idxmax(), "Alumno"]
alumnos_en_riesgo = df[df["Promedio"] < 7].shape[0]
mejor_materia = df[materias].mean().idxmax()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Promedio general", promedio_general)

with col2:
    st.metric("Mejor alumno", mejor_alumno)

with col3:
    st.metric("Alumnos en riesgo", alumnos_en_riesgo)

with col4:
    st.metric("Mejor materia", mejor_materia)

st.divider()

# -----------------------------
# Contenido principal
# -----------------------------

tab1, tab2, tab3 = st.tabs([
    "📋 Tabla general",
    "📈 Gráficas",
    "🧠 Análisis automático"
])

with tab1:
    st.subheader("Tabla de calificaciones")

    st.dataframe(
        df_filtrado,
        use_container_width=True,
        hide_index=True
    )

    st.write("También podemos ordenar los alumnos por promedio:")

    df_ordenado = df.sort_values("Promedio", ascending=False)

    st.dataframe(
        df_ordenado[["Alumno", "Promedio", "Estado"]],
        use_container_width=True,
        hide_index=True
    )

with tab2:
    st.subheader("Promedios por materia")

    promedio_materias = df[materias].mean().round(2)

    st.bar_chart(promedio_materias)

    st.subheader(f"Calificaciones en {materia_seleccionada}")

    grafica_materia = df[["Alumno", materia_seleccionada]].set_index("Alumno")

    st.bar_chart(grafica_materia)

    st.subheader("Promedio por alumno")

    promedio_alumnos = df[["Alumno", "Promedio"]].set_index("Alumno")

    st.bar_chart(promedio_alumnos)

with tab3:
    st.subheader("Análisis automático del grupo")

    materia_mas_alta = promedio_materias.idxmax()
    materia_mas_baja = promedio_materias.idxmin()

    promedio_mas_alto = promedio_materias.max()
    promedio_mas_bajo = promedio_materias.min()

    st.success(
        f"La materia con mejor rendimiento es **{materia_mas_alta}**, "
        f"con un promedio de **{promedio_mas_alto}**."
    )

    st.warning(
        f"La materia que necesita más atención es **{materia_mas_baja}**, "
        f"con un promedio de **{promedio_mas_bajo}**."
    )

    if alumnos_en_riesgo > 0:
        st.error(
            f"Hay **{alumnos_en_riesgo} alumno(s)** con promedio menor a 7. "
            "Se recomienda darles seguimiento."
        )

        st.write("Alumnos en riesgo:")

        alumnos_riesgo = df[df["Promedio"] < 7][["Alumno", "Promedio", "Estado"]]

        st.dataframe(
            alumnos_riesgo,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.success("No hay alumnos en riesgo. El grupo va bastante bien.")

    st.divider()

    st.subheader("Conclusión general")

    if promedio_general >= 8:
        st.info(
            "El grupo tiene un rendimiento alto. En general, las calificaciones son buenas "
            "y solo sería necesario reforzar algunos temas específicos."
        )
    elif promedio_general >= 7:
        st.info(
            "El grupo tiene un rendimiento aceptable, pero todavía hay áreas que pueden mejorar."
        )
    else:
        st.info(
            "El grupo necesita apoyo general, ya que el promedio está por debajo del nivel esperado."
        )

# -----------------------------
# Footer
# -----------------------------

st.divider()
st.caption("Ejemplo creado con Python, Pandas y Streamlit.")