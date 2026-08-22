\# pdf-data



Repositorio de datos para el microproyecto de clasificación supervisada de noticias en español provenientes de texto y archivos PDF.



\## Dataset



\- Nombre: Spanish News Classification

\- Fuente: https://huggingface.co/datasets/mteb/SpanishNewsClassification

\- Revisión: `9f568e396857395bd803c63452b83316124d31c9`

\- Formato: Parquet

\- Registros: 2.048

\- Variables principales: `text` y `label`

\- Número de categorías: 12

\- Licencia declarada: MIT



\## Categorías



| Etiqueta | Categoría |

|---:|---|

| 0 | Alimentación |

| 1 | Astronomía |

| 2 | Economía |

| 3 | Moda |

| 4 | Medicina |

| 5 | Defensa |

| 6 | Motor |

| 7 | Entretenimiento |

| 8 | Política |

| 9 | Religión |

| 10 | Deportes |

| 11 | Tecnología |



\## Versionamiento con DVC



El directorio `data/raw/spanish-news-classification` está controlado por DVC. Git almacena el archivo descriptor `data/raw/spanish-news-classification.dvc`, pero no almacena directamente el dataset.



Actualmente no se utiliza un remoto DVC. El dataset puede reconstruirse desde su fuente pública usando la revisión exacta indicada anteriormente.



\## Reconstrucción del dataset



Desde la raíz del repositorio y con el entorno virtual activado:



```powershell

python -m pip install "dvc==3.67.1" "huggingface\_hub==1.28.0"

hf download mteb/SpanishNewsClassification --repo-type dataset --revision 9f568e396857395bd803c63452b83316124d31c9 --local-dir ".\\data\\raw\\spanish-news-classification"

Remove-Item -LiteralPath ".\\data\\raw\\spanish-news-classification\\.cache" -Recurse -Force -ErrorAction SilentlyContinue

dvc add ".\\data\\raw\\spanish-news-classification"

dvc status

```



El resultado esperado de `dvc status` es:



```text

Data and pipelines are up to date.

```



\## Uso previsto



El dataset se utilizará para entrenar y evaluar un clasificador supervisado de noticias en español. En una fase posterior, el sistema extraerá texto de archivos PDF y asignará una de las doce categorías mediante el modelo empaquetado y desplegado como API.

