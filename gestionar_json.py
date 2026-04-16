import os
import json

def cargar(nombre_archivo: str) -> list:
    """
    Carga los datos desde un archivo JSON.
    Parámetros:
        nombre_archivo (str): Nombre del archivo JSON a cargar.
    Retorna:
        list: Lista de diccionarios con los datos, o lista vacía si el archivo no existe o hay error.
    """
    try:
        if os.path.exists(nombre_archivo):
            with open(nombre_archivo, "r") as archivo:
                return json.load(archivo)
        else:
            return []
    except json.JSONDecodeError as ex:
        print(ex)
        return []

def guardar(nombre_archivo: str, lista_datos: list) -> None:
    """
    Guarda la lista de datos en un archivo JSON.
    Parámetros:
        nombre_archivo (str): Nombre del archivo JSON donde guardar.
        lista_datos (list): Lista de diccionarios a guardar.
    Retorna:
        None
    """
    with open(nombre_archivo, "w") as archivo:
        json.dump(lista_datos, archivo, indent=4)

def generar_id(datos: list) -> int:
    """
    Genera un nuevo ID basado en los IDs existentes en la lista.
    Parámetros:
        datos (list): Lista de diccionarios con los registros.
    Retorna:
        int: El nuevo ID a asignar.
    """
    if not datos:
        return 1
    return max(elemento.get("id", 0) for elemento in datos) + 1