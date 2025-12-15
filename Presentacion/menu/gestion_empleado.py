from DAO.empleado_DAO import registrar_empleado, mostrar_empleados, buscar_empleados, modificar_empleado, eliminar_empleado
from Presentacion.menu.clear_terminal import clear_terminal

from termcolor import colored

def gestion_empleado():
    while True:
        option = input(f"""{'='*30}\n{'MENU PRINCIPAL':^30}\n{'='*30}
1. Registrar Empleado
2. Mostrar Empleados
3. Buscar Empleado
4. Modificar Empleado
5. Eliminar Empleado
6. Volver Atras
{'='*30}
Seleccione una Opcion: """)

        match option:
            case '1':
                clear_terminal()
                if registrar_empleado():
                    print(colored('\n[+] Empleado Creado con Exito\n','green'))
                else:
                    print(colored('\n[!] No se ha podido crear el Empleado.\n','red'))

            case '2':
                clear_terminal()
                mostrar_empleados()

            case '3':
                clear_terminal()
                try:
                    employee_name = int(input('Ingrese el nombre del empleado: '))
                    data = buscar_empleados(employee_name)

                    if data:
                        print(colored(f'ID: {data[0]} || Empleado: {data[1]} || Gerente: {data[2]} || Fecha: {data[3]} || Salario: {data[4]} || Departamento: {data[5]}' , 'blue'))
                except ValueError:
                    print(colored('\n[!] ID Invalida. Intente Nuevamente...\n'))

            case '4':
                clear_terminal()
                try:
                    mostrar_empleados()
                    employee_name = int(input(colored("[+] Introduce el ID del empleado a editar: ", 'green')))

                    nombre = input(colored('\n[+] Ingresa el nombre: ', 'grey'))
                    apellido = input(colored('[+] Ingresa el Apellido: ', 'grey'))
                    correo = input(colored('[+] Ingresa el Correo: ', 'grey'))
                    telefono = input(colored('[+] Ingresa el telefono: ', 'grey'))
                    salario = input(colored('[+] Ingresa el Salario: ', 'grey'))

                    if modificar_empleado(id_empleado=employee_name, empleado=(nombre,apellido, correo, telefono, salario)):
                        print(colored('\n[+] Empleado Modificado Con exito\n','green'))

                    else:
                        print(colored('\n[+] Error al Modificar el Empleado\n','red'))
                except ValueError:
                    print('ID invalido. Intente Nuevamente')
            case '5':
                clear_terminal()
                employee_id = int(input(colored('[+] Ingresa El ID del Empleado a Eliminar: ')))

                if buscar_empleados(employee_id):
                    if eliminar_empleado(employee_id):
                        print(colored('\n[+] Empleado Eliminado con Exito\n','green'))

                    else:
                        print(colored(f'\n[!] Error Para eliminar el empleado: {employee_id}\n'))

                else:
                    print(colored(f'[!] No Existe el Empleado {employee_id}'))

            case '6':
                return

            case _:
                clear_terminal()
                print('[+] Opcion Invalida. Intenta Nuevamente...')

if __name__ =='__main__':
    gestion_empleado()