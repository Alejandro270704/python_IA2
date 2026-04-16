from validaciones import validar_entero, validar_texto
from datetime import datetime, date, timedelta
from gestionar_json import *
from logs import historial

def transformar_estado(estado: int) -> str:
    """
    Transforma un ID de estado en su descripción textual.
    Parámetros:
        estado (int): ID del estado (1, 2 o 3).
    Retorna:
        str: Descripción del estado.
    """
    mapeo = {1: 'Activo', 2: 'En reparación', 3: 'Inactiva'}
    return mapeo.get(estado, 'Desconocido')

def transformar_tipo(tipo: int) -> str:
    """
    Transforma un ID de tipo de usuario en su descripción textual.
    Parámetros:
        tipo (int): ID del tipo (1 o 2).
    Retorna:
        str: Descripción del tipo.
    """
    mapeo = {1: 'Residente', 2: 'Administrador'}
    return mapeo.get(tipo, 'Desconocido')

def solicitar_fecha_inicio() -> date:
    """
    Solicita al usuario una fecha de inicio.
    Retorna:
        date: La fecha ingresada.
    """
    anio = validar_entero('Ingrese el año de la solicitud: ')
    mes = validar_entero('Ingrese el mes de la solicitud: ')
    dia = validar_entero('Ingrese el dia de la solicitud: ')
    return date(anio, mes, dia)

def gestionar(id: int, elemento: dict) -> None:
    """
    Gestiona un préstamo, actualizando el stock si hay suficiente.
    Parámetros:
        id (int): ID de la herramienta.
        elemento (dict): Diccionario del préstamo.
    Retorna:
        None
    """
    registros = cargar('herramientas.json')
    for elemento_herramienta in registros:
        if elemento_herramienta.get('id', 'Clave no encontrada') == id:
            if elemento_herramienta.get('cantidad') >= elemento.get('cantidad', 'Clave no encontrada'):
                cantidad_prestamo = elemento.get('cantidad', 'Clave no encontrada')
                cantidad_herramienta = elemento_herramienta.get('cantidad', 'Clave no encontrada')
                elemento_herramienta['cantidad'] = cantidad_herramienta - cantidad_prestamo
                elemento['estado'] = 'Aceptada'
                elemento['observaciones'] = 'Se aprueba la solicitud, NO olvides devolver la herramienta en su fecha destinada'
                print(f'Se acepta la solicitud debido a que hay stock de la herramienta, y queda un total de {elemento_herramienta.get('cantidad', 'clave no encontrada')} unidades de esa herramienta en Stock')
                guardar('herramientas.json', registros)
            else:
                elemento['estado'] = 'Rechazada'
                elemento['observaciones'] = 'Se rechaza por no haber stock disponible'
                print('No se puede gestionar esta solicitud debido a que no hay suficiente Stock')
                historial('Se solicito un prestamo de herramienta pero fue rechazado por no haber suficiente stock solicitado')

def rechazar(elemento: dict) -> None:
    """
    Rechaza un préstamo solicitando el motivo.
    Parámetros:
        elemento (dict): Diccionario del préstamo.
    Retorna:
        None
    """
    elemento['observaciones'] = validar_texto('Ingrese el motivo por el cual rechaza la solicitud de prestamo: ', 1, 100)
    elemento['estado'] = 'Rechazada'




    
