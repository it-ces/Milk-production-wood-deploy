#this contain the main app
import streamlit as st
import numpy as np
import pickle
import matplotlib.pyplot as plt

# ----------------------------
#   Cargar modelos estimados
# ----------------------------
with open("parametros_wood.pkl", "rb") as f:
    parametros = pickle.load(f)

# Modelo Wood
def wood(t, a, b, c):
    return a * (t**b) * np.exp(-c * t)

# Calcular pico
def calcular_pico(a, b, c):
    t_pico = b / c
    y_pico = wood(t_pico, a, b, c)
    return t_pico, y_pico

# -------------------
#   INTERFAZ STREAMLIT
# -------------------

st.title("🐄 Predicción de producción de leche (Modelo de Wood)")
st.write("Modelo no lineal por raza. Entrenado con datos reales-sintéticos.")

raza = st.selectbox("Seleccione la raza", list(parametros.keys()))
semanas = st.number_input("Días posparto", 1, 360, 1) # minimun value, maximun value, 1 by default.

# Obtener parámetros
a = parametros[raza]["a"]
b = parametros[raza]["b"]
c = parametros[raza]["c"]

# Predicción
pred = wood(semanas, a, b, c)
t_pico, y_pico = calcular_pico(a, b, c)

st.subheader("📘 Predicción")
st.write(f"Producción estimada en semana {semanas}: **{pred:.2f} litros/día**")

st.subheader("🌟 Pico de producción")
st.write(f"Semana del pico: **{t_pico:.1f}**")
st.write(f"Producción máxima: **{y_pico:.2f} litros/día**")

# -------------------
#   GRÁFICA
# -------------------
t_plot = np.linspace(1, 360, 360)
y_plot = wood(t_plot, a, b, c)

plt.figure(figsize=(8,4))
plt.plot(t_plot, y_plot)
plt.scatter([t_pico], [y_pico])
plt.title(f"Curva de lactancia - {raza}")
plt.xlabel("Semanas posparto")
plt.ylabel("Litros/día")

st.pyplot(plt)
