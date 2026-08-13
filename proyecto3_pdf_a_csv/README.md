# Extracción de tablas de PDF a CSV

Script en Python que extrae tablas estructuradas de un PDF (por ejemplo,
facturas, listados de inventario o reportes con formato consistente) y las
convierte en un archivo CSV limpio y listo para usar.

## Problema que resuelve

Muchas empresas reciben información en PDF (facturas de proveedores,
listados de piezas, reportes) que necesitan pasar a una hoja de cálculo
para analizarla o cargarla a un sistema. Copiar esto a mano es lento;
este script lo automatiza cuando el PDF tiene una estructura de tabla
razonablemente consistente.

## Importante: cuándo SÍ funciona bien este enfoque

Este script funciona muy bien con PDFs que tienen tablas nativas bien
definidas (generados digitalmente, no escaneados). Para PDFs escaneados
o con diseño muy irregular (títulos mezclados con texto, columnas que
cambian de un documento a otro), la extracción automática pierde
precisión y se necesita revisión manual — esa es una limitación real
que cualquier freelancer serio debe reconocer ante un cliente.

## Qué hace el script

1. Abre el PDF y recorre cada página.
2. Detecta y extrae las tablas presentes.
3. Convierte cada tabla en un DataFrame de pandas.
4. Limpia espacios y convierte columnas numéricas.
5. Exporta todo a un CSV único.

## Tecnologías

- `pdfplumber` para detectar y extraer tablas del PDF
- `pandas` para limpiar y exportar los datos
- `reportlab` (solo para generar el PDF de ejemplo de este demo)

## Cómo usarlo

```bash
pip install pdfplumber pandas
python pdf_a_csv.py
```

Esto lee `factura_ejemplo.pdf` y genera `factura_extraida.csv`.

## Archivos incluidos

- `factura_ejemplo.pdf` — PDF de muestra con una tabla de repuestos
- `factura_extraida.csv` — resultado de la extracción
- `pdf_a_csv.py` — el script
