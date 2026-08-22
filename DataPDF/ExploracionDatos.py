import os
import pymupdf  # Reemplaza 'fitz' para quitar el warning de deprecación
import pandas as pd
import matplotlib.pyplot as plt

# 1. Definir rutas 
DIRECTORIO_ACTUAL = os.path.dirname(os.path.abspath(__file__))
RUTA_DATOS = os.path.join(DIRECTORIO_ACTUAL, "El Dia _ diario liberal de la mañana")
CARPETA_SALIDA = os.path.join(DIRECTORIO_ACTUAL, "data", "processed")
os.makedirs(CARPETA_SALIDA, exist_ok=True)

# 2. Recorrer y analizar cada archivo PDF
archivos = [f for f in os.listdir(RUTA_DATOS) if f.lower().endswith(".pdf")]
print(f"Total de archivos encontrados: {len(archivos)}\n")

registros = []

for i, archivo in enumerate(archivos, start=1):
    ruta_pdf = os.path.join(RUTA_DATOS, archivo)
    tamano_mb = os.path.getsize(ruta_pdf) / (1024 * 1024)
    
    try:
        doc = pymupdf.open(ruta_pdf)
        num_paginas = len(doc)
        texto_acumulado = ""
        paginas_con_texto_nativo = 0
        
        for pagina in doc:
            texto = pagina.get_text().strip()
            texto_acumulado += texto
            if len(texto) > 40:  # Si contiene texto digital legible sin OCR
                paginas_con_texto_nativo += 1
        
        es_escaneo_puro = (paginas_con_texto_nativo == 0)
        
        registros.append({
            "archivo": archivo,
            "paginas": num_paginas,
            "tamano_mb": round(tamano_mb, 2),
            "caracteres_nativos": len(texto_acumulado),
            "es_escaneo_puro": es_escaneo_puro,
            "pct_paginas_nativas": round((paginas_con_texto_nativo / num_paginas) * 100, 1) if num_paginas > 0 else 0
        })
        doc.close()
        print(f"[{i}/{len(archivos)}] {archivo} | Páginas: {num_paginas} | Tamaño: {tamano_mb:.2f} MB | Escaneo Puro: {es_escaneo_puro}")
    except Exception as error:
        print(f"Error procesando {archivo}: {error}")

# 3. Consolidar DataFrame y exportar resultados
df_resumen = pd.DataFrame(registros)
ruta_csv = os.path.join(CARPETA_SALIDA, "resumen_eda_el_dia.csv")
df_resumen.to_csv(ruta_csv, index=False)
print(f"\nResultados guardados en: {ruta_csv}")

# 4. Mostrar resumen en consola
print("\n" + "="*50)
print("RESUMEN ESTADÍSTICO DE LA COLECCIÓN")
print("="*50)
print(df_resumen.describe())

# 5. Generar gráficas 
if not df_resumen.empty:
    plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
    
    # Gráfica 1: Distribución de páginas
    plt.figure(figsize=(8, 4))
    plt.hist(df_resumen['paginas'], bins=8, color='#1f77b4', edgecolor='black', alpha=0.8)
    plt.title("Distribución del Número de Páginas por Edición", fontsize=12, fontweight='bold')
    plt.xlabel("Número de Páginas")
    plt.ylabel("Cantidad de Ediciones")
    plt.tight_layout()
    ruta_grafica_1 = os.path.join(CARPETA_SALIDA, "distribucion_paginas.png")
    plt.savefig(ruta_grafica_1, dpi=300)
    plt.close()
    
    # Gráfica 2: Proporción de escaneos
    plt.figure(figsize=(6, 4))
    df_resumen['es_escaneo_puro'].value_counts().plot(kind='bar', color=['#d95f02', '#7570b3'], edgecolor='black')
    plt.title("¿Es imagen escaneada pura? (Requiere OCR)", fontsize=12, fontweight='bold')
    plt.xlabel("Es Escaneo Puro (True/False)")
    plt.ylabel("Cantidad de Documentos")
    plt.xticks(rotation=0)
    plt.tight_layout()
    ruta_grafica_2 = os.path.join(CARPETA_SALIDA, "distribucion_tipo_documento.png")
    plt.savefig(ruta_grafica_2, dpi=300)
    plt.close()

    print(f"Gráficas guardadas en: {CARPETA_SALIDA}")