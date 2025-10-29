import streamlit as st
import pandas as pd

# Título de la app
st.title("Catálogo de Libros")

# Leer CSV
nombre_archivo_csv = 'libros_extraidos.csv'
df_libros = pd.read_csv(nombre_archivo_csv)

# Mostrar información general
st.subheader("Datos cargados desde CSV")
st.write(f"Cantidad de libros: {len(df_libros)}")
st.dataframe(df_libros)  # Muestra todas las filas

# Estadística visual: cantidad de libros por rating
st.subheader("Cantidad de libros por rating")
conteo_ratings = df_libros['Rating_Estrellas'].value_counts().sort_index()
st.bar_chart(conteo_ratings)

