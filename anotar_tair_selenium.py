import pandas as pd
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager

# Leer archivo de entrada
df = pd.read_excel("gene_ids.xlsx")

# Crear nuevas columnas vacías
df["Gene Symbol"] = ""
df["Description"] = ""

# Configurar Selenium con Chrome
chrome_options = Options()
chrome_options.add_argument("--headless")  # Quita esta línea si quieres ver el navegador
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)

# Función para obtener info desde TAIR con Selenium
def obtener_info_tair(gene_id):
    url = f"https://www.arabidopsis.org/servlets/TairObject?type=locus&name={gene_id}"
    driver.get(url)
    time.sleep(1.5)

    try:
        content = driver.find_element(By.CLASS_NAME, "content")
        texto = content.text.strip()

        otros_nombres = ""
        descripcion = []

        for linea in texto.split("\n"):
            if "Other Names:" in linea:
                otros_nombres = linea.replace("Other Names:", "").strip()
            else:
                descripcion.append(linea.strip())

        descripcion_final = " ".join(descripcion).strip()
        return otros_nombres, descripcion_final

    except NoSuchElementException:
        print(f"No se encontró contenido para {gene_id}")
        return "", ""

# Recorrer todos los Gene IDs
for idx, row in df.iterrows():
    gene_id = row["Gene ID"]
    print(f"Buscando: {gene_id}")
    otros_nombres, descripcion = obtener_info_tair(gene_id)
    df.at[idx, "Gene Symbol"] = otros_nombres
    df.at[idx, "Description"] = descripcion

# Cerrar navegador
driver.quit()

# Guardar archivo final
df.to_excel("genes_anotados_v4.xlsx", index=False)
print("Hecho. Archivo guardado como genes_anotados_v4.xlsx")
