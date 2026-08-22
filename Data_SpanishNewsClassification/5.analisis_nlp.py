import pandas as pd
from collections import Counter
import re
import nltk
from nltk.corpus import stopwords

# Descargar las stopwords
nltk.download('stopwords', quiet=True)
stop_words = set(stopwords.words('spanish'))

# 1. Cargar los datos
df = pd.read_csv("Data_SpanishNewsClassification/train.csv")

# 2. Tokenizar el texto
def limpiar_texto(texto):
    # Convertir a minúsculas y quitar caracteres no alfabéticos
    texto = re.sub(r'[^a-záéíóúñü\s]', '', str(texto).lower())
    # Dividir por palabras
    palabras = texto.split()
    # Filtrar stopwords y palabras muy cortas (menores a 3 caracteres)
    palabras_filtradas = [w for w in palabras if w not in stop_words and len(w) > 2]
    return palabras_filtradas

print("Procesando textos de las noticias...")

todas_las_palabras = []
for texto in df['text']:
    todas_las_palabras.extend(limpiar_texto(texto))

# 3. Obtener las 20 palabras más comunes en todo el dataset
frecuencia_palabras = Counter(todas_las_palabras).most_common(20)

print("\n=== Las 20 palabras más frecuentes en el dataset ===")
for palabra, frec in frecuencia_palabras:
    print(f"{palabra}: {frec} veces")