from DAO.departamento_DAO import registrar_departamento, mostrar_departamentos, buscar_departamento, modificar_departamento, eliminar_departamento
from Presentacion.menu.clear_terminal import clear_terminal

from termcolor import colored

def gestion_departamento():
    while True:
        option = input(f"""{'='*30}\n{'MENU DEPARTAMENTO':^30}\n{'='*30}
1. Registrar Departamento
2. Mostrar Departamentos
3. Buscar Departamento
4. Modificar Departamento
5. Eliminar Departamento
6. Volver Atras
{'='*30}
Seleccione una Opcion: """)

        match option:
            case '1':
                clear_terminal()
                if registrar_departamento():
                    print(colored('\n[+] Departamento Creado con Exito\n','green'))
                else:
                    print(colored('\n[!] No se ha podido crear el Departamento.\n','red'))

            case '2':
                clear_terminal()
                mostrar_departamentos()

            case '3':
                clear_terminal()
                department_name = input('Ingrese el nombre del departamento: ').strip()
                data = buscar_departamento(department_name)

                if data:
                    print(colored(f'\nID: {data[0]} || Departamento: {data[1]} || Gerente: {data[2]} {data[3]}', 'blue'))

            case '4':
                clear_terminal()
                mostrar_departamentos()
                try:
                    department_name = int(input(colored("\n[+] Introduce el ID del departamento a editar: ", 'green')))
                    new_agent = int(input(colored("[+] Ingrese el id del nuevo agente: ", 'grey')))
                    while True:
                        new_name = input(colored("\n[+] Ingrese el nuevo nombre del departamento: ", 'grey'))
                        if not new_name:
                            print(colored('[+]El nombre no puede estar Vacio','red'))
                        else:
                            break

                    if modificar_departamento(id_departamento=department_name, departamento=(new_agent,new_name)):
                        print(colored('\n[+] Departamento Modificado Con exito\n','green'))
                    else:
                        print(colored('\n[+] Error al Modificar el Departamento\n','red'))

                except ValueError:
                    print('ID invalido. Intente Nuevamente')
            case '5':
                clear_terminal()
                mostrar_departamentos()
                department_id = input(colored('[+] Ingresa El ID del Departamento a Eliminar: '))

                if buscar_departamento(department_id):
                    if eliminar_departamento(int(department_id)):
                        print(colored('\n[+] Departamento Eliminado con Exito\n','green'))

                    else:
                        print(colored(f'\n[!] Error Para eliminar el departamento: {department_id}\n'))

                else:
                    print(colored(f'[!] No Existe el Departamento {department_id}'))

            case '6':
                return

            case _:
                clear_terminal()
                print('\n[+] Opcion Invalida. Intenta Nuevamente...\n')

if __name__ =='__main__':
    gestion_departamento()