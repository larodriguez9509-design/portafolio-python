# Web Scraping: Extracción de catálogo de productos

Script en Python que extrae información de listados de productos (título,
precio, disponibilidad, calificación) desde un sitio web y la exporta a un
archivo CSV limpio y listo para usar.

## Problema que resuelve

Muchos negocios necesitan monitorear precios de competidores, recopilar
listados de productos, o extraer datos de directorios web de forma
recurrente. Hacerlo a mano es lento y propenso a errores; este script lo
automatiza.

## Cómo funciona

1. Recorre las páginas del catálogo de un sitio web.
2. Extrae los campos relevantes de cada producto con BeautifulSoup.
3. Limpia los datos (por ejemplo, convierte precios de texto a número).
4. Exporta todo a un CSV ordenado con pandas.
5. Incluye pausas entre peticiones para no sobrecargar el servidor
   (buena práctica de scraping ético).

## Tecnologías

- `requests` — para descargar las páginas
- `BeautifulSoup` — para parsear el HTML y extraer los datos
- `pandas` — para limpiar y exportar los resultados

## Cómo usarlo

```bash
pip install requests beautifulsoup4 pandas
python scraper.py
```

Esto genera `libros_extraidos.csv` con todos los productos encontrados.

## Nota sobre el sitio de ejemplo

Este demo usa [books.toscrape.com](https://books.toscrape.com), un sitio
público creado específicamente para practicar web scraping de forma legal
y ética (no requiere permisos ni viola términos de servicio). El mismo
código, adaptado a los selectores CSS correspondientes, funciona para
cualquier sitio real (tiendas online, directorios, listados de empleo, etc.).

`libros_extraidos_ejemplo.csv` muestra el resultado esperado.
