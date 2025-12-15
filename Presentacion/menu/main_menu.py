from Presentacion.menu.gestion_departamento import gestion_departamento
from Presentacion.menu.gestion_empleado import gestion_empleado
from Presentacion.menu.gestion_permisos import gestion_permisos
from Presentacion.menu.gestion_proyecto import gestion_proyectos
from Presentacion.menu.gestion_sistema import gestion_sistema
from Presentacion.menu.gestion_usuario import gestion_usuario
from Presentacion.menu.clear_terminal import clear_terminal

from termcolor import colored
def menu_principal():
    while True:
        option = input(f"""{'='*30}\n{'MENU PRINCIPAL':^30}\n{'='*30}
1. Gestionar empleados
2. Gestionar Permisos
3. Gestion del Sistema
4. Gestionar Usuarios
5. Gestionar Departamentos
6. Gestionar Proyectos
7. Cerrar Sesion
{'='*30}

Seleccione una opción: """)

        match option:
            case '1':
                gestion_empleado()
            case '2':
                gestion_permisos()
            case '3':
                gestion_sistema()
            case '4':
                gestion_usuario()
            case '5':
                gestion_departamento()
            case '6':
                gestion_proyectos()
            case '7':
                print('\n[+] Hasta luego...\n\n')
                return None

            case _:
                print(colored('\n[+] Opcion Fuera de rango. Intenta Nuevamnete...\n\n','red'))

if __name__ == "__main__":
    menu_principal()