from DAO.sistema_DAO import asignar_empleado_departamento,quitar_empleado_departamento,asignar_empleado_proyecto,quitar_empleado_proyecto,registrar_horas
from termcolor import colored
from Presentacion.menu.clear_terminal import clear_terminal
from DAO.empleado_DAO import mostrar_empleados
from DAO.proyecto_DAO import mostrar_proyectos

def gestion_sistema():
    while True:
        option = input(f"""\n{'='*35}\n{'GESTIÓN DEL SISTEMA':^35}\n{'='*35}
1. Asignar Empleado a Departamento
2. Quitar Empleado a Departamento
3. Asignar Empleado a Proyecto
4. Quitar Empleado a Proyecto
5. Registrar Horas
6. Volver Atrás
{'='*35}
Seleccione una opción: """)
        match option:
            case '1':
                clear_terminal()
                asignar_empleado_departamento()
            case '2':
                clear_terminal()
                quitar_empleado_departamento()
            case '3':
                clear_terminal()
                try:
                    mostrar_empleados()
                    id_empleado= int(input('[+] ID del empleado: '))
                    mostrar_proyectos()
                    id_proyecto= int(input('[+] ID del proyecto: '))

                    if asignar_empleado_proyecto(id_empleado,id_proyecto):
                        print(colored('[+] Empleado asignado al proyecto correctamente', 'green'))
                except ValueError:
                    print(colored('[!] Id invalido', 'red'))
            case '4':
                clear_terminal()
                try:
                    mostrar_empleados()
                    id_empleado= int(input('[+] ID del empleado: '))
                    mostrar_proyectos()
                    id_proyecto= int(input('[+] ID del proyecto: '))

                    if quitar_empleado_proyecto(id_empleado, id_proyecto):
                        print(colored('Empleado eliminado al proyecto correctamente', 'green'))
                except ValueError:
                    print(colored('Id invalido', 'red'))
            case '5':
                clear_terminal()
                registrar_horas()
            case '6':
                clear_terminal()
                return
            case _:
                clear_terminal()
                print(colored("Opción inválida, intenta nuevamente.", "red"))

if __name__ == '__main__':
    gestion_sistema()