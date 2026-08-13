"""
Extrae tablas de un PDF (por ejemplo, facturas o listados con estructura
de tabla consistente) y las exporta a CSV.

Uso:
    python pdf_a_csv.py

Entrada:
    factura_ejemplo.pdf
Salida:
    factura_extraida.csv
"""

import pdfplumber
import pandas as pd


def extraer_tablas_de_pdf(ruta_pdf):
    """Extrae todas las tablas encontradas en un PDF y las junta en un DataFrame."""
    todas_las_tablas = []

    with pdfplumber.open(ruta_pdf) as pdf:
        for num_pagina, pagina in enumerate(pdf.pages, start=1):
            tablas = pagina.extract_tables()

            for tabla in tablas:
                if not tabla or len(tabla) < 2:
                    continue  # tabla vacía o sin filas de datos

                encabezados = tabla[0]
                filas = tabla[1:]
                df = pd.DataFrame(filas, columns=encabezados)
                df["Pagina_origen"] = num_pagina
                todas_las_tablas.append(df)

    if not todas_las_tablas:
        return pd.DataFrame()

    return pd.concat(todas_las_tablas, ignore_index=True)


def limpiar_datos_extraidos(df):
    """Limpieza básica: espacios y tipos numéricos."""
    for col in df.select_dtypes(include=["object", "string"]).columns:
        df[col] = df[col].apply(lambda x: str(x).strip() if pd.notna(x) else x)

    # Convertir columnas numéricas conocidas si existen
    for col in ["Cantidad", "Precio_Unitario"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    return df


if __name__ == "__main__":
    df = extraer_tablas_de_pdf("factura_ejemplo.pdf")
    df = limpiar_datos_extraidos(df)
    df.to_csv("factura_extraida.csv", index=False, encoding="utf-8-sig")
    print(f"Listo. {len(df)} filas extraídas y guardadas en factura_extraida.csv")
    print(df)
