from gestionar_txt import *
from datetime import datetime

def historial(mensaje: str) -> None:
    """
    Registra un mensaje en el historial con la fecha actual.
    Parámetros:
        mensaje (str): Mensaje a registrar.
    Retorna:
        None
    """
    fecha = str(datetime.now())
    accion = mensaje + ' en la fecha de ' + fecha
    print(accion)
    guardar_txt('historial.txt', accion)


