
import pandas as pd
import requests
import time

# Ruta a tu archivo .xls original
input_file = "gene_ids.xlsx"
output_file = "genes_anotados.xlsx"

# Leer el archivo Excel original (.xls)
df = pd.read_excel(input_file, engine="openpyxl")

# Función para obtener símbolo y descripción del gen desde Ensembl Plants
def get_gene_info(gene_id):
    url = f"https://rest.ensembl.org/lookup/symbol/arabidopsis_thaliana/{gene_id}?content-type=application/json"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return data.get("display_name", ""), data.get("description", "")
    except Exception as e:
        print(f"Error con {gene_id}: {e}")
    return "", ""

# Aplicar la búsqueda a cada Gene ID
gene_symbols = []
gene_descriptions = []

for gene_id in df["Gene ID"]:
    if pd.isna(gene_id):
        gene_symbols.append("")
        gene_descriptions.append("")
    else:
        symbol, description = get_gene_info(gene_id.strip())
        print(f"{gene_id} → {symbol}")
        gene_symbols.append(symbol)
        gene_descriptions.append(description)
        time.sleep(0.2)  # para no saturar la API

# Agregar columnas nuevas
df["Gene Symbol"] = gene_symbols
df["Descripción"] = gene_descriptions

# Guardar como nuevo archivo Excel
df.to_excel(output_file, index=False)
print(f"\n✅ Archivo guardado como '{output_file}'")
