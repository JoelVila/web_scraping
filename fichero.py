import requests
from bs4 import BeautifulSoup
import pandas as pd
import re

URL_BASE = 'http://books.toscrape.com/'
response = requests.get(URL_BASE)

# Verificar que la solicitud fue exitosa
if response.status_code != 200:
    print(f"Error al acceder a la página. Código de estado: {response.status_code}")
else:

    # Crear el objeto BeautifulSoup
    soup = BeautifulSoup(response.text, 'html.parser')

    datos_libros = []

    # Encontrar todos los artículos (libros) en la página
    articulos_libros = soup.find_all('article', class_='product_pod')

    for libro in articulos_libros:

        titulo = libro.h3.a['title']


        precio_texto = libro.find('p', class_='price_color').text.strip()
        precio = float(re.sub(r'[^\d.]', '', precio_texto))  # Elimina cualquier cosa que no sea dígito o punto


        rating_clase = libro.find('p', class_=re.compile(r'star-rating'))

        # Mapear las clases a un valor numérico
        rating_map = {
            'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5
        }

        # Extraer la palabra del rating (e.g., 'Three')
        rating_palabra = rating_clase['class'][-1]
        rating_numerico = rating_map.get(rating_palabra, 0)

        # Enlace relativo de la portada
        enlace_portada_relativo = libro.find('img', class_='thumbnail')['src']
        enlace_portada_completo = URL_BASE + enlace_portada_relativo.replace('../', '')

        # Agregar los datos extraídos a la lista
        datos_libros.append({
            'Titulo': titulo,
            'Precio_EUR': precio,
            'Rating_Estrellas': rating_numerico,
            'Rating_Texto': rating_palabra,
            'URL_Portada': enlace_portada_completo
        })


    df_libros = pd.DataFrame(datos_libros)

    nombre_archivo_csv = 'libros_extraidos.csv'

    df_libros.to_csv(nombre_archivo_csv, index=False, encoding='utf-8')

    print("--- Proceso Finalizado ---")
    print(f"Se extrajeron {len(df_libros)} libros de la página principal.")
    print(f"Datos guardados exitosamente en el archivo: {nombre_archivo_csv}")
    print("\nVista previa de los datos:")
    print(df_libros.head())