from DAO.proyecto_DAO import registrar_proyecto,mostrar_proyectos,buscar_proyecto,modificar_proyecto,eliminar_proyecto
from DTO.Proyecto import Proyecto
from Presentacion.menu.clear_terminal import clear_terminal
from termcolor import colored


def gestion_proyectos():
    while True:
        option = input(f"""\n{'='*30}\n{'GESTION DE PROYECTOS':^30}\n{'='*30}
1. Registrar Proyecto
2. Mostrar Proyectos
3. Buscar Proyecto
4. Modificar Proyecto
5. Eliminar Proyecto
6. Volver Atras
{'='*30}
Seleccione una Opcion: """)

        match option:
            case '1':
                clear_terminal()
                nombre = input('[+] Nombre del proyecto: ')
                descripcion = input('[+] Descripción: ')
                fecha_inicio = input('[+] Fecha inicio (YYYY-MM-DD): ')

                proyecto = Proyecto(nombre, descripcion, fecha_inicio)

                if registrar_proyecto(proyecto):
                    print(colored('\n[+] Proyecto creado con éxito\n', 'green'))
                else:
                    print(colored('\n[!] Error al crear el proyecto\n', 'red'))

            case '2':
                clear_terminal()
                mostrar_proyectos()
            case '3':
                clear_terminal()
                try:
                    id_proyecto= int(input('[+] ID del proyecto: '))
                    data= buscar_proyecto(id_proyecto)
                    if data:
                        print(colored(f'\nID: {data[0]} || {data[1]} || {data[2]} || Fecha inicio: {data[3]}', 'blue'))
                    else:
                        print(colored('[!] Proyecto no encontrado','yellow'))
                except ValueError:
                    print(colored('[!] ID invalido', 'red'))

            case '4':
                clear_terminal()
                try:
                    mostrar_proyectos()
                    id_proyecto= int(input('[+] ID del proyecto a modificar: '))
                    nombre= input('[+] Nuevo nombre: ')
                    descripcion= input('[+] Nueva descripción: ')

                    proyecto= Proyecto(nombre,descripcion)

                    if modificar_proyecto(id_proyecto,proyecto):
                        print(colored('\n[+] Proyecto modificado con éxito\n', 'green'))
                    else:
                        print(colored('\n[!] Error al modificar el proyecto\n', 'red'))
                except ValueError:
                    print(colored('[!] ID invalido', 'red'))

            case '5':
                clear_terminal()
                try:
                    mostrar_proyectos()
                    id_proyecto= int(input('[+] ID del proyecto a eliminar: '))
                    if eliminar_proyecto(id_proyecto):
                        print(colored('\n[+] Proyecto eliminado con éxito\n', 'green'))
                    else:
                        print(colored('\n[!] Error al eliminado el proyecto\n', 'red'))
                except ValueError:
                    print(colored('[!] ID invalido', 'red'))

            case '6':
                return
            case _:
                clear_terminal()
                print(colored('[!] Opción inválida', 'red'))






if __name__ == '__main__':
    gestion_proyectos()