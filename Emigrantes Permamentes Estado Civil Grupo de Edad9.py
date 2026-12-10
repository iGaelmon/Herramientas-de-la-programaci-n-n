import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
#import matlib.pylplot as plt

tabla_raw=pd.read_csv("Emigrantes Permamentes Estado Civil Grupo de Edad.csv",sep=",",encoding="Latin-1",header=2)
#display(tabla_raw)
print(tabla_raw)

solo_total=tabla_raw.iloc[1:4,:]

print(solo_total)

# Datos
categorias = ["20-29","30-39","40-49"]
valores1 = solo_total["Emigran                                             2020 - 2024"]
valores2 = solo_total["Retrornan                                     2020-2024"]
valores3 = solo_total["Diferencia"]

# Posiciones de las barras
x = np.arange(len(categorias))
ancho = 0.25  # ancho de cada barra

# Crear las barras
barra20=plt.bar(x - ancho, valores1, width=ancho, label='Emigra', color='skyblue')
barra30=plt.bar(x, valores2, width=ancho, label='Retorna', color='orange')
barra40=plt.bar(x + ancho, valores3, width=ancho, label='Diferencia', color='lightgreen')
for barras in [barra20,barra30,barra40]:
    for bar in barras:
        plt.text(bar.get_x()+ bar.get_width()/2,bar.get_height()+0.5,f'{bar.get_height():.0f}',ha="center",va="bottom",fontsize=9)

# Etiquetas y título
plt.xlabel('Edades')
plt.ylabel('Cantidad')
plt.title('Emigrantes que se quedaron en el país de destino según estado civil y grupo de edad')
plt.xticks(x, categorias)
plt.legend()

# Mostrar la gráfica
plt.show()
