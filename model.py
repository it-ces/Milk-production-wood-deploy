# model
import pandas as pd 
import numpy as np
from scipy.optimize import curve_fit
import pickle

df = pd.read_csv("https://raw.githubusercontent.com/it-ces/Datasets/refs/heads/main/wood_model_milk.csv")
print(df.head())

# Modelo de Wood
def wood(t, a, b, c):
    return a * (t**b) * np.exp(-c * t)

razas = df["breed"].unique()
parametros = {}

for r in razas:
    sub = df[df["breed"] == r]

    t = sub["DaysInMilk"].values
    y = sub["production"].values

    # Estimación por curve_fit
    popt, _ = curve_fit(wood, t, y, p0=[20, 0.2, 0.003])

    a, b, c = popt
    parametros[r] = {"a": a, "b": b, "c": c}

# Guardar parámetros
with open("parametros_wood.pkl", "wb") as f:
    pickle.dump(parametros, f)

print("Modelo entrenado y parámetros guardados:")
print(parametros)
