"""
Limpieza y estandarización de datos: toma un CSV "sucio" (típico de listas
de inventario/repuestos con inconsistencias) y lo deja limpio, marcando
las filas que necesitan revisión manual en vez de adivinar.

Uso:
    python limpiar_datos.py

Entrada:
    repuestos_sucio.csv
Salida:
    repuestos_limpio.csv
"""

import pandas as pd
import re

# Diccionario de términos aprobados (en un caso real, el cliente lo provee)
TERMINOLOGIA_APROBADA = {
    "filtro de aceite": "Filtro de Aceite",
    "filtro aceite": "Filtro de Aceite",
    "filtro de cabina": "Filtro de Cabina",
}

CAMPOS_OBLIGATORIOS = ["Marca", "Modelo", "Anio", "Numero_OEM"]


def limpiar_numero_oem(valor):
    """Quita espacios, guiones y barras; deja el número en mayúsculas."""
    if pd.isna(valor) or str(valor).strip() == "":
        return None
    return re.sub(r"[\s\-/]", "", str(valor)).upper()


def estandarizar_nombre_pieza(valor):
    """Normaliza el nombre de la pieza contra el diccionario aprobado."""
    if pd.isna(valor):
        return None, True
    clave = str(valor).strip().lower()
    if clave in TERMINOLOGIA_APROBADA:
        return TERMINOLOGIA_APROBADA[clave], False
    return str(valor).strip(), True  # no encontrado -> marcar para revisión


def limpiar_archivo(ruta_entrada, ruta_salida):
    df = pd.read_csv(ruta_entrada)

    # 1. Limpiar espacios en columnas de texto
    for col in df.select_dtypes(include=["object", "string"]).columns:
        df[col] = df[col].apply(lambda x: str(x).strip() if pd.notna(x) else x)

    # 2. Normalizar marca (capitalización consistente)
    df["Marca"] = df["Marca"].apply(lambda x: x.title() if pd.notna(x) else x)

    # 3. Limpiar número OEM (quitar espacios/guiones/barras)
    df["Numero_OEM"] = df["Numero_OEM"].apply(limpiar_numero_oem)

    # 4. Estandarizar nombre de pieza + marcar los no reconocidos
    resultado = df["Nombre_pieza"].apply(estandarizar_nombre_pieza)
    df["Nombre_pieza"] = resultado.apply(lambda x: x[0])
    df["Revisar_nombre_pieza"] = resultado.apply(lambda x: x[1])

    # 5. Detectar duplicados (mismo OEM + mismo modelo)
    df["Duplicado"] = df.duplicated(subset=["Numero_OEM", "Modelo"], keep=False)

    # 6. Detectar campos obligatorios faltantes
    df["Campos_faltantes"] = df[CAMPOS_OBLIGATORIOS].isnull().any(axis=1)

    # 7. Columna resumen: qué filas necesitan revisión humana
    df["Necesita_revision"] = (
        df["Revisar_nombre_pieza"] | df["Duplicado"] | df["Campos_faltantes"]
    )

    df.to_csv(ruta_salida, index=False, encoding="utf-8-sig")

    print(f"Filas totales: {len(df)}")
    print(f"Filas marcadas para revisión manual: {df['Necesita_revision'].sum()}")
    print(f"Guardado en: {ruta_salida}")

    return df


if __name__ == "__main__":
    limpiar_archivo("repuestos_sucio.csv", "repuestos_limpio.csv")
