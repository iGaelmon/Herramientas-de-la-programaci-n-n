import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# -------------------------------------------------------------------------
# 1. Cargar archivo (Excel o CSV)
# -------------------------------------------------------------------------
df = pd.read_excel(r"C:\Users\da.garciasa\Downloads\Según sexo y grupo de edad.csv")   # O usa read_csv si es CSV

# -------------------------------------------------------------------------
# 2. Filtrar solo las filas que representan grupos de edad (no Totales)
# -------------------------------------------------------------------------
df = df.loc[df["Edad"].str.contains("-", regex=False)].copy()

# -------------------------------------------------------------------------
# 3. Crear columnas para las diferencias (si no están creadas)
# -------------------------------------------------------------------------
df["Total_Diferencia"] = df["Total_Emigran"] - df["Total_Retornan"]
df["Hombres_Diferencia"] = df["Hombres_Emigran"] - df["Hombres_Retornan"]
df["Mujeres_Diferencia"] = df["Mujeres_Emigran"] - df["Mujeres_Retornan"]

# -------------------------------------------------------------------------
# 4. Graficar barras
# -------------------------------------------------------------------------
edades = df["Edad"]

x = np.arange(len(edades))
width = 0.25

plt.figure(figsize=(12,6))

plt.bar(x - width, df["Total_Diferencia"], width, label="Total")
plt.bar(x, df["Hombres_Diferencia"], width, label="Hombres")
plt.bar(x + width, df["Mujeres_Diferencia"], width, label="Mujeres")

# Etiquetas y título
plt.xlabel("Grupo de edad")
plt.ylabel("Cantidad de emigrantes que permanecieron en el extranjero")
plt.title("Diferencia de emigrantes que permanecen en el extranjero por sexo y grupo de edad")
plt.xticks(x, edades)
plt.legend()

# Mostrar valores encima de las barras
for i, v in enumerate(df["Total_Diferencia"]):
    plt.text(i - width, v + 100, str(v), ha='center', fontsize=8)

for i, v in enumerate(df["Hombres_Diferencia"]):
    plt.text(i, v + 100, str(v), ha='center', fontsize=8)

for i, v in enumerate(df["Mujeres_Diferencia"]):
    plt.text(i + width, v + 100, str(v), ha='center', fontsize=8)

plt.tight_layout()
plt.show()

