import menu
import my_module
import pandas as pd
import webbrowser
import os


while True:
    menu.mostrar_menu()
    opcion = input("Elige una opción: ").strip()
    if opcion == "1":
        print("Opcion1 elegida")
        df = my_module.leer_csv("console-sales.csv")
        # Guarda una tabla HTML con estilos y barras de scroll
        my_module.pintar_html(df)
        break        
    elif opcion == "2":
        print("Abrimos otro fichero de datos")
        df = my_module.leer_csv("vgsales.csv")
        my_module.pintar_html(df)
        break
    elif opcion == "3":             
        df = my_module.leer_csv("data\raw\videogames.csv")
        # Mostrar los primeros registros
        print(df.head())
        # Información de las columnas
        print(df.info())
        # Estadísticas descriptivas
        print(df.describe())
        # Comprobar valores nulos
        print(df.isnull().sum())
        
        my_module.pintar_html(df)
        break
    elif opcion == "4":
        print("Saliendo del programa...")
        break
    else:
        print("Opción no válida. Inténtalo de nuevo.")
