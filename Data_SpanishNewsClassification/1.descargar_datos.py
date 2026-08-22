import os
import pandas as pd
from datasets import load_dataset

# 1. Descargar el dataset oficial desde Hugging Face
dataset = load_dataset("mteb/SpanishNewsClassification")

# 2. Obtener la ruta
carpeta_actual = os.path.dirname(__file__)

# 3. Guardar los archivos CSV
for split in dataset.keys():
    df = pd.DataFrame(dataset[split])
    ruta_archivo = os.path.join(carpeta_actual, f"{split}.csv")
    df.to_csv(ruta_archivo, index=False)
    print(f"Guardado: {ruta_archivo}")