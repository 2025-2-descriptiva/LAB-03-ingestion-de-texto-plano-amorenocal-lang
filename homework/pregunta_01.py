"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta.
"""



def pregunta_01():
    """
    Construya y retorne un dataframe de Pandas a partir del archivo
    'files/input/clusters_report.txt'. Los requierimientos son los siguientes:

    - El dataframe tiene la misma estructura que el archivo original.
    - Los nombres de las columnas deben ser en minusculas, reemplazando los
      espacios por guiones bajos.
    - Las palabras clave deben estar separadas por coma y con un solo
      espacio entre palabra y palabra.


    """
    import pandas as pd  # type: ignore
    import re
    
    with open('files/input/clusters_report.txt', 'r', encoding='utf-8') as f:
        content = f.read()
    
    pattern = r'\n\s*(\d+)\s+(\d+)\s+([0-9,]+)\s*%\s*(.*?)(?=\n\s*\d+\s+\d+\s+|\n\s*$|$)'
    matches = re.findall(pattern, content, re.DOTALL)
    clusters = []
    cantidad_palabras = []
    porcentajes = []
    principales_palabras = []
    
    for match in matches:
        cluster_num = int(match[0])
        cantidad = int(match[1])
        porcentaje_str = match[2].replace(',', '.')
        porcentaje = float(porcentaje_str)
        palabras_text = match[3]
        palabras_clave = re.sub(r'\s+', ' ', palabras_text.strip())
        palabras_clave = palabras_clave.rstrip('.')
        palabras_clave = re.sub(r'\s*,\s*', ', ', palabras_clave)
        palabras_clave = palabras_clave.strip()
        clusters.append(cluster_num)
        cantidad_palabras.append(cantidad)
        porcentajes.append(porcentaje)
        principales_palabras.append(palabras_clave)
    
    df = pd.DataFrame({
        'cluster': clusters,
        'cantidad_de_palabras_clave': cantidad_palabras,
        'porcentaje_de_palabras_clave': porcentajes,
        'principales_palabras_clave': principales_palabras
    })
    
    return df
