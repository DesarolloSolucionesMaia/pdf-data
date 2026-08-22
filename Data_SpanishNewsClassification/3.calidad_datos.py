import pandas as pd

# Cargar los datos
df = pd.read_csv("Data_SpanishNewsClassification/train.csv")

print("=== Análisis de Calidad de Datos ===")

# 1. Verificación adicional de valores nulos
nulos_text = df['text'].isnull().sum()
nulos_label = df['label'].isnull().sum()
print(f"Valores nulos en 'text': {nulos_text}")
print(f"Valores nulos en 'label': {nulos_label}")

# 2. Verificar si hay textos que solo contienen espacios en blanco
textos_vacios = df[df['text'].astype(str).str.strip() == ''].shape
print(f"Noticias vacías (solo espacios en blanco): {textos_vacios}")

# 3. Verificar duplicados
duplicados_completos = df.duplicated().sum()
duplicados_texto = df.duplicated(subset=['text']).sum()
print(f"Filas completamente duplicadas: {duplicados_completos}")
print(f"Noticias con el mismo texto repetido: {duplicados_texto}")