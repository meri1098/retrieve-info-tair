import pandas as pd

# Leer archivo original con tus Gene IDs
df_genes = pd.read_excel("gene_ids.xlsx")

# Leer archivo descargado de TAIR con descripciones
df_tair = pd.read_excel("gene_descriptions.xlsx")

# Verificamos las columnas disponibles
print("Columnas en archivo de descripciones:", df_tair.columns)

# Unimos por el identificador de gen (ambos archivos tienen 'Gene ID')
df_final = pd.merge(df_genes, df_tair, on="Gene ID", how="left")

# Eliminamos columna duplicada
df_final.drop(columns=["gene id"], inplace=True)

# Renombramos columnas útiles si lo deseas
df_final.rename(columns={
    "primary gene symbol": "Gene Symbol",
    "gene description": "Description",
    "all gene symbols": "All Gene Symbols"
}, inplace=True)

# Guardar el archivo final con las anotaciones
df_final.to_excel("genes_anotados_final.xlsx", index=False)

print("✅ Listo. Archivo generado como 'genes_anotados_final.xlsx'")
