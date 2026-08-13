"""
Web Scraper: extrae listados de libros (título, precio, disponibilidad, rating)
desde books.toscrape.com — un sitio público creado específicamente para
practicar web scraping de forma ética y legal.

Uso:
    python scraper.py

Salida:
    libros_extraidos.csv
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"
RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def extraer_pagina(pagina):
    """Extrae todos los libros de una página del catálogo."""
    url = BASE_URL.format(pagina)
    respuesta = requests.get(url, timeout=10)

    if respuesta.status_code != 200:
        return None  # ya no hay más páginas

    soup = BeautifulSoup(respuesta.text, "html.parser")
    libros = soup.select("article.product_pod")

    datos = []
    for libro in libros:
        titulo = libro.h3.a["title"]
        precio = libro.select_one("p.price_color").text.strip().replace("£", "")
        disponibilidad = libro.select_one("p.instock.availability").text.strip()
        clase_rating = libro.select_one("p.star-rating")["class"][1]
        rating = RATING_MAP.get(clase_rating, None)

        datos.append({
            "Titulo": titulo,
            "Precio_GBP": float(precio),
            "Disponibilidad": disponibilidad,
            "Rating_1_a_5": rating,
        })

    return datos


def extraer_catalogo_completo(max_paginas=5):
    """Recorre varias páginas del catálogo y junta todos los resultados."""
    todos_los_libros = []

    for pagina in range(1, max_paginas + 1):
        print(f"Extrayendo página {pagina}...")
        datos = extraer_pagina(pagina)

        if datos is None:
            print("No hay más páginas.")
            break

        todos_los_libros.extend(datos)
        time.sleep(1)  # pausa respetuosa entre peticiones

    return todos_los_libros


if __name__ == "__main__":
    libros = extraer_catalogo_completo(max_paginas=5)
    df = pd.DataFrame(libros)
    df.to_csv("libros_extraidos.csv", index=False, encoding="utf-8-sig")
    print(f"\nListo. {len(df)} libros guardados en libros_extraidos.csv")
