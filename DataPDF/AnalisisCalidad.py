import os
import pymupdf

DIRECTORIO_ACTUAL = os.path.dirname(os.path.abspath(__file__))
RUTA_DATOS = os.path.join(DIRECTORIO_ACTUAL, "El Dia _ diario liberal de la mañana")
archivos = [f for f in os.listdir(RUTA_DATOS) if f.lower().endswith(".pdf")]

# Tomar la primera edición para inspección cualitativa
doc = pymupdf.open(os.path.join(RUTA_DATOS, archivos[0]))
muestra_texto = doc[0].get_text()[:1500]  # Primeros 1500 caracteres

print(f"=== MUESTRA DE TEXTO EXTRAÍDO ({archivos[0]} - Pág 1) ===")
print(muestra_texto)
doc.close()