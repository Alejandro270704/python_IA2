import os
import json

def cargar_txt(nombre_archivo: str) -> str:
    """
    Carga el contenido de un archivo de texto.
    Parámetros:
        nombre_archivo (str): Nombre del archivo de texto a cargar.
    Retorna:
        str: Contenido del archivo, o cadena vacía si no existe.
    """
    try:
        if os.path.exists(nombre_archivo):
            with open(nombre_archivo, "r", encoding="utf-8") as archivo:
                return archivo.read()
        else:
            return ""
    except Exception as e:
        print(f'{e}, Hay un error en la funcion de cargar txt')
        return ""

def guardar_txt(nombre_archivo: str, mensaje: str) -> None:
    """
    Guarda un mensaje en un archivo de texto, agregándolo al final.
    Parámetros:
        nombre_archivo (str): Nombre del archivo de texto.
        mensaje (str): Mensaje a guardar.
    Retorna:
        None
    """
    with open(nombre_archivo, "a", encoding="utf-8") as archivo:
        archivo.write(mensaje + "\n")
