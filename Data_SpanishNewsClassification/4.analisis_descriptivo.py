import pandas as pd
import matplotlib.pyplot as plt

# Cargar los datos
df = pd.read_csv("Data_SpanishNewsClassification/train.csv")

# Calcular metricas basicas
df["cant_palabras"] = df["text"].apply(lambda x: len(str(x).split()))
distribucion = df["label"].value_counts().sort_index()

# Construir los graficos
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
distribucion.plot(kind="bar", color="skyblue", edgecolor="black")
plt.title("Distribucion de clases")
plt.xlabel("Categoria")
plt.ylabel("Noticias")

plt.subplot(1, 2, 2)
df["cant_palabras"].plot(kind="hist", bins=30, color="lightgreen", edgecolor="black")
plt.title("Distribucion de palabras")
plt.xlabel("Palabras")
plt.ylabel("Frecuencia")

plt.tight_layout()

# Guardar el grafico
plt.savefig('Data_SpanishNewsClassification/analisis_descriptivo.png')
print("Grafico guardado exitosamente.")
