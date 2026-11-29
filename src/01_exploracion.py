import pandas as pd

# Ruta del fichero CSV
ruta_csv = "data/raw/videogames.csv"

# Cargar el fichero en un DataFrame
df = pd.read_csv(ruta_csv)

# Mostrar los primeros registros
print("\n--- CABECERA ---")
print(df.head(20))

###################Dimensiones y estructura##############################
# Número de filas y columnas
print("\n--- DIMENSIONES ---")
print(df.shape)

# Número de registros
print("\n--- NUMERO DE REGISTROS ---")
print(len(df))

# Información general
print("\n--- INFORMACION DEL DATAFRAME ---")
df.info()

# Nombre de las columnas
print("\n--- COLUMNAS ---")
print(df.columns.tolist())

######################Calidad de los datos#############################
# Contabilizar valores nulos
print("\n--- VALORES NULOS ---")
print(df.isnull().sum())

# Contabilizar registros duplicados
print("\n--- REGISTROS DUPLICADOS ---")
print(df.duplicated().sum())


# Comprobar valores únicos por columna
print("\n--- VALORES UNICOS ---")
print(df.nunique())

###############Estadísticas##############

# Estadísticas de las columnas numéricas
print("\n--- ESTADISTICAS DESCRIPTIVAS ---")
print(df.describe())

# Estadísticas incluyendo columnas de texto
print("\n--- ESTADISTICAS COMPLETAS ---")
print(df.describe(include="all"))

# Ejercicio Jaime
print("\n--- 5 Distribuidoras con más ventas ---")
print(df.groupby("Publisher")["Global_Sales"].sum().sort_values(ascending=False).head(5))
print("\n--- 5 Sistemas con más ventas ---")
print(df.groupby("Platform")["Global_Sales"].sum().sort_values(ascending=False).head(5))
print("\n--- 5 Años con más ventas ---")
print(df.groupby("Year")["Global_Sales"].sum().sort_values(ascending=False).head(5))
print("\n--- 5 Distribuidoras con más juegos ---")
print(df.value_counts("Publisher").head(5))
print("\n--- 5 Sistemas con más juegos ---")
print(df.value_counts("Platform").head(5))
print("\n--- 5 Años con más juegos ---")
print(df.value_counts("Year").head(5))
print("\n--- 5 años con mejor media de ventas ---")
print(df.groupby("Year")["Global_Sales"].mean().sort_values(ascending=False).head(5))
#print((df.groupby("Year")["Global_Sales"].sum().sort_values(ascending=False).head(1))/(df.value_counts("Year").head(1)))

print("\n--- 10 plataformas mejor vendidas ---")
print(df.groupby("Platform")["Global_Sales"].sum().sort_values(ascending=False).head(10))

print("\n--- INFORMACION DEL DATAFRAME ---")
df.info()

# INVESTIGACIÓN DE VALORES NULOS

print("\n--- VIDEOJUEGOS SIN AÑO ---")
print(df[df["Year"].isnull()][["Name", "Platform", "Genre"]].head(10))

print("\n--- VIDEOJUEGOS SIN DISTRIBUIDORA ---")
print(df[df["Publisher"].isnull()][["Name", "Platform", "Year"]].head(10))

print("\n--- REGISTROS CON ALGÚN VALOR NULO ---")
print(df[df.isnull().any(axis=1)].shape)

print("\n--- REGISTROS DUPLICADOS ---")
print(df.duplicated().sum())

print("\n--- PRUEBA ---")
print(df[df["Publisher"]=="Nintendo"][["Name", "Platform", "Year","Global_Sales"]].head(10))
print(df[(df["Publisher"]=="Nintendo") & (df["Platform"]=="Wii")][["Name", "Platform", "Year","Global_Sales"]].head(10))

exit();

####################VISUALIZACION DE DATOS########################
######Ranking de plataformas########

import matplotlib.pyplot as plt
import seaborn as sns


# Agrupar ventas por plataforma
ventas_plataforma = (
    df.groupby("Platform")["Global_Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

# Crear gráfico
plt.figure(figsize=(18, 8))

sns.barplot(
    x=ventas_plataforma.index,
    y=ventas_plataforma.values
)

plt.title("Top 10 plataformas por ventas mundiales")
plt.xlabel("Plataforma")
plt.ylabel("Ventas (millones de unidades)")

plt.tight_layout()
plt.show()
