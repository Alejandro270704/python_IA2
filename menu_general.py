from validaciones import validar_menu
from menu_categoria import menu_categoria
from menu_herramientas import menu_herramienta
from menu_usuario import menu_usuario
from menu_prestamo_admin import menu_prestamo_admin
from menu_consultas import menu_reportes
from permisos import login
from gestionar_json import cargar
from logs import historial
from menu_prestamo_residente import menu_prestamo_residente

def menu_general() -> None:
    """
    Menú general del sistema.
    Retorna:
        None
    """
    permiso = login()
    while True:
        if permiso == 'admin':
            op_menu_admin = validar_menu('''
                                        /\\______________/\\
                                        /  ¡BIENVENIDO A!  \\
                                        |      APP: TU       |
                                        |AMIGO DEL VECINDARIO|
                                        \\  ____________  /
                                        \\/            \\/

                                        ********* HOLA ADMIN **************
                                        Selecciona una opción:
                                        -----------------------
                                        1) Gestionar Herramientas
                                        2) Gestionar Categoria de Herramientas
                                        3) Gestionar Usuarios
                                        4) Gestionar Prestamos
                                        5) Consultar Reportes
                                        6) Salir
                                        -----------------------
                                        >>>''', 1, 6)
            match op_menu_admin:
                case 1:
                    if not cargar('categorias.json'):
                        print('Primero debe registrar al menos una categoría.')
                    else:
                        menu_herramienta()
                case 2:
                    menu_categoria()
                case 3:
                    menu_usuario()
                case 4:
                    if not cargar('usuarios.json') or not cargar('herramientas.json'):
                        print('Primero debe registrar al menos un usuario y una herramienta.')
                    else:
                        menu_prestamo_admin()
                case 5:
                    if not cargar('prestamos.json') or not cargar('herramientas.json'):
                        print('No hay préstamos o herramientas para consultar.')
                    else:
                        menu_reportes()
                case 6:
                    historial('Sesión de administrador cerrada')
                    break
        else:
            op_menu_residente = validar_menu('''
                                        /\\______________/\\
                                        /  ¡BIENVENIDO A!  \\
                                        |      APP: TU       |
                                        |AMIGO DEL VECINDARIO|
                                        \\  ____________  /
                                        \\/            \\/

                                        ********* HOLA RESIDENTE **************
                                        Selecciona una opción:
                                        -----------------------
                                        1) Solicitar Préstamo
                                        2) Consultar Mis Préstamos
                                        3) Salir
                                        -----------------------
                                        >>>''', 1, 3)
            match op_menu_residente:
                case 1:
                    if not cargar('usuarios.json') or not cargar('herramientas.json'):
                        print('No se puede solicitar préstamo sin usuarios y herramientas registradas.')
                    else:
                        menu_prestamo_residente()
                case 2:
                    menu_prestamo_residente()
                case 3:
                    historial('Sesión de residente cerrada')
                    break
                    
