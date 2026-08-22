import pandas as pd

# Cargar archivo
df = pd.read_csv("Data_SpanishNewsClassification/train.csv")

# 1. Ver tamaño del dataset
print("=== Dimensiones ===")
print(f"Total de noticias: {df.shape} filas")
print(f"Columnas: {list(df.columns)}")

# 2. Información del tipo de datos
print("\n=== Información general ===")
print(df.info())

# 3. Ver muestra (las primeras 3 filas)
print("\n=== Muestra de datos ===")
pd.set_option('display.max_colwidth', 100)
print(df.head(3))