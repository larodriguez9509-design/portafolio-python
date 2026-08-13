# Limpieza y estandarización de datos (Data Cleaning)

Script en Python que toma un archivo CSV con inconsistencias típicas de
listas de inventario (mayúsculas/minúsculas mezcladas, espacios extra,
números con formato inconsistente, duplicados, campos vacíos) y lo deja
limpio, estandarizado y con las filas dudosas marcadas para revisión
manual — nunca inventa datos faltantes.

## Problema que resuelve

Es común recibir listas de productos, contactos o inventario con errores
de captura: "Toyota" y "toyota " tratados como cosas distintas, números
de referencia con guiones inconsistentes, filas duplicadas, etc. Corregir
esto a mano en archivos grandes es lento; este script lo automatiza y
deja claro qué necesita revisión humana.

## Qué hace el script

1. Quita espacios en blanco sobrantes en todas las columnas de texto.
2. Normaliza mayúsculas/minúsculas de forma consistente.
3. Limpia números de referencia (quita espacios, guiones, barras).
4. Estandariza nombres usando un diccionario de términos aprobados.
5. Detecta filas duplicadas.
6. Detecta campos obligatorios faltantes.
7. Agrega una columna `Necesita_revision` para que el humano revise
   solo lo dudoso, en vez de todo el archivo.

## Tecnologías

- `pandas` para manipulación y limpieza de datos
- `re` (expresiones regulares) para limpiar formatos de texto

## Cómo usarlo

```bash
pip install pandas
python limpiar_datos.py
```

Esto lee `repuestos_sucio.csv` y genera `repuestos_limpio.csv`.

## Archivos incluidos

- `repuestos_sucio.csv` — datos de ejemplo "antes"
- `repuestos_limpio.csv` — resultado "después"
- `limpiar_datos.py` — el script
