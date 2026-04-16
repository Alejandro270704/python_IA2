def validar_entero(mensaje: str) -> int:
    """
    Valida que el usuario ingrese un número entero positivo.
    Parámetros:
        mensaje (str): Mensaje a mostrar al usuario para solicitar el número.
    Retorna:
        int: El número entero validado.
    """
    while True:
        try:
            dato = int(input(mensaje))
            if dato > 0:
                return dato
            print('Error. Ingrese un numero positivo.')
        except ValueError:
            print('Error, solo se admiten números enteros.')

def validar_decimales(mensaje: str) -> float:
    """
    Valida que el usuario ingrese un número decimal positivo.
    Parámetros:
        mensaje (str): Mensaje a mostrar al usuario para solicitar el número.
    Retorna:
        float: El número decimal validado.
    """
    while True:
        try:
            dato = float(input(mensaje))
            if dato > 0:
                return dato
            print('Error. Ingrese un numero positivo real.')
        except ValueError:
            print('Error, solo se admiten números decimales.')

def validar_texto(mensaje: str, cantidad_minima: int, cantidad_maxima: int) -> str:
    """
    Valida que el texto ingresado tenga entre cantidad_minima y cantidad_maxima caracteres y no esté vacío.
    Parámetros:
        mensaje (str): Mensaje a mostrar al usuario.
        cantidad_minima (int): Longitud mínima del texto.
        cantidad_maxima (int): Longitud máxima del texto.
    Retorna:
        str: El texto validado.
    """
    while True:
        dato = input(mensaje)
        caracteres = len(dato.strip())
        if cantidad_minima <= caracteres <= cantidad_maxima and dato.strip():
            return dato
        print('Error, el texto debe tener entre {} y {} caracteres y no estar vacío.'.format(cantidad_minima, cantidad_maxima))

def validar_menu(mensaje: str, minimo: int, maximo: int) -> int:
    """
    Valida que la opción del menú esté entre minimo y maximo.
    Parámetros:
        mensaje (str): Mensaje del menú a mostrar.
        minimo (int): Valor mínimo permitido.
        maximo (int): Valor máximo permitido.
    Retorna:
        int: La opción validada.
    """
    op = validar_entero(mensaje)
    while op < minimo or op > maximo:
        op = validar_entero('Error intentelo nuevamente: ')
    return op