import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

tabla=pd.read_csv("Evolucion de Emigrantes 2020-2023.csv",sep=",",encoding="Latin-1",header=1)

x=tabla["Años"]
y=tabla["Residentes"]

plt.figure(figsize=(8,7))


plt.yticks([2_900_000,3_000_000,3_100_000, 3_200_000, 3_300_000,3_400_000, 3_500_000],fontsize=14)
plt.xticks([2020,2021,2022,2023],fontsize=14)



plt.plot(x, y, marker='o', linestyle='-', color='c')

for i in range(len(x)):
    plt.text(x[i], y[i]-24000, str(y[i]), fontsize=15, ha='center', va='baseline',color="black")

plt.title("Peruanos residentes en el extranjero",fontsize=16,color="b")
plt.xlabel("Años", fontsize=16)
plt.ylabel("Residentes (millones)", fontsize=16)

plt.show()
