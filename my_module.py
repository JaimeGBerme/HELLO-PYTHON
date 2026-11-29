
def sumvalores(numerOne,numberTwo,numberThree):
    print(numerOne+numberTwo+numberThree)
def imprimir(value):
    print(value)
def leer_csv(ruta,separador=",",encoding="utf-8"):
    import pandas as pd
    df=pd.read_csv(ruta, sep=separador, encoding=encoding) # lee un csv; separador ',';codificacion;ruta
    pd.set_option('display.max_rows', None)
    pd.set_option('display.max_columns', None)
    pd.set_option('display.width', None)
    return df
def pintar_html(df,ruta_html="tabla_datos.html"):
    import os
    import webbrowser
    # Guarda una tabla HTML con estilos y barras de scroll
    ruta_html = os.path.abspath(ruta_html)
    html = f"""
    <html>
    <head><meta charset="utf-8"></head>
    <body>
    <div style="overflow: auto; max-height: 90vh; border: 1px solid #ccc;">
        {df.to_html()}
    </div>
    </body>
    </html>
    """

    with open(ruta_html, "w", encoding="utf-8") as f:
        f.write(html)

    webbrowser.open(f"file://{ruta_html}")    