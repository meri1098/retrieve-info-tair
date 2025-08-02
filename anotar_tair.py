import pandas as pd
import requests
from bs4 import BeautifulSoup
import time

# Leer archivo de entrada
df = pd.read_excel("gene_ids.xlsx")

# Crear nuevas columnas vacías
df["Gene Symbol"] = ""
df["Description"] = ""

# Función para obtener info desde TAIR
def obtener_info_tair(gene_id):
    url = f"https://www.arabidopsis.org/servlets/TairObject?type=locus&name={gene_id}"
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")

        # Extraer bloque de descripción principal
        desc_div = soup.find("td", class_="content")

        if not desc_div:
            return "", ""

        texto = desc_div.get_text(separator="\n").strip()

        # Separar en líneas y buscar "Other Names"
        lineas = texto.split("\n")
        otros_nombres = ""
        descripcion = []

        for linea in lineas:
            if "Other Names:" in linea:
                otros_nombres = linea.replace("Other Names:", "").strip()
            else:
                descripcion.append(linea.strip())

        descripcion_final = " ".join(descripcion).strip()
        return otros_nombres, descripcion_final

    except Exception as e:
        print(f"Error con {gene_id}: {e}")
        return "", ""

# Recorrer todos los Gene IDs
for idx, row in df.iterrows():
    gene_id = row["Gene ID"]
    print(f"Buscando: {gene_id}")
    otros_nombres, descripcion = obtener_info_tair(gene_id)
    df.at[idx, "Gene Symbol"] = otros_nombres
    df.at[idx, "Description"] = descripcion
    time.sleep(1)  # para no saturar el servidor

# Guardar archivo final
df.to_excel("genes_anotados_v4.xlsx", index=False)
print("Hecho. Archivo guardado como genes_anotados_v4.xlsx")
