'''
 3  Análisis temporal simulado

Enunciado

1. Usa NumPy para generar una serie de 30 valores simulando temperaturas diarias entre  10º y 30º.
2. Crea un DataFrame con columna `"Día"` y `"Temperatura"`.
3. Encuentra:
   * temperatura máxima
   * mínima
   * media
4. Representa las temperaturas en un  gráfico de área.
'''
# imports
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


tempe = np.random.uniform(10, 30, 30)
tempe = np.round(tempe, 2)
print(tempe)

df = pd.DataFrame({
    "Día": np.arange(1, 31),
    "Temperatura": tempe
})


max_temp = df["Temperatura"].max()
min_temp = df["Temperatura"].min()
mean_temp = df["Temperatura"].mean()

print("Temperatura máxima:", round(max_temp, 2))
print("Temperatura mínima:", round(min_temp, 2))
print("Temperatura media:", round(mean_temp, 2))

plt.figure(figsize=(10,6))
plt.fill_between(df["Día"], df["Temperatura"], color="lightgrey", alpha=0.4)
plt.plot(df["Día"], df["Temperatura"], color="Slateblue", alpha=0.8)
plt.title("Temperaturas diarias")
plt.xlabel("Día")
plt.ylabel("Temperatura (ºC)")
plt.show()
