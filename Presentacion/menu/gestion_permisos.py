from DAO.permisos_DAO import asignar_permisos, quitar_permisos, mostrar_permisos
from DAO.usuario_DAO import mostrar_usuarios
from termcolor import colored


def gestion_permisos():
    while True:
        option = input(f"""{'='*30}\n{'MENU PRINCIPAL':^30}\n{'='*30}
1. Asignar Permisos
2. Quitar Permisos
3. Volver
{'='*30}
Seleccione una Opcion: """)

        match option:
            case '1':
                while True:
                    try:
                        mostrar_usuarios()
                        user_id = int(input(colored('\n[+] Introduce el ID del Usuario: ')))
                        mostrar_permisos()
                        perm = int(input(colored('\n[+] Introduce El permiso: ')))

                        if asignar_permisos(user_id, perm):
                            print(colored('[+] permisos Agregado con exito.','green'))
                        else:
                            print(colored('[!] Error Al agregar un permiso.','red'))

                        continuar = input(colored('¿Desea agregar otro permiso? (si/no): ', 'yellow')).lower()
                        if continuar != 'si':
                            return

                    except ValueError:
                        print(colored('\n[!] Permiso Invalido o ID. Intente Nuevamente...\n'))

            case '2':
                while True:
                    try:
                        mostrar_usuarios()
                        user_id = int(input(colored('\n[+] Introduce el ID del Usuario: ')).strip())
                        mostrar_permisos()

                        perm = int(input(colored('\n[+] Introduce El permiso: ')).strip())

                        if quitar_permisos(user_id, perm):
                            print(colored('[+] permisos eliminado con exito.','green'))
                        else:
                            print(colored('[!] Error Al Eliminar el permiso un permiso.','red'))
                        continuar = input(colored('¿Desea agregar otro permiso? (si/no): ', 'yellow')).lower()
                        if continuar != 'si':
                            return
                    except ValueError:
                        print(colored('\n[!] Permiso Invalido o ID. Intente Nuevamente...\n'))
            case _:
                return

if __name__ == '__main__':
    gestion_permisos()