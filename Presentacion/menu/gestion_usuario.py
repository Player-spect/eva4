from DAO.usuario_DAO import registrar_usuario, mostrar_usuarios, buscar_usuario, modificar_usuario, eliminar_usuario, generate_psw


from Presentacion.menu.clear_terminal import clear_terminal


from termcolor import colored

def gestion_usuario():
    while True:
        option = input(f"""\n{'='*30}\n{'MENU GESTION USUARIO':^30}\n{'='*30}
1. Registrar Usuario
2. Mostrar Usuarios
3. Buscar Usuario
4. Modificar Usuario
5. Eliminar Usuario
6. Volver Atras
{'='*30}
Seleccione una Opcion: """)

        match option:
            case '1':
                clear_terminal()
                if registrar_usuario():
                    print(colored('\n[+] Usuario Creado con Exito\n','green'))
                else:
                    print(colored('\n[!] No se ha podido crear el Usuario.\n','red'))

            case '2':
                clear_terminal()
                mostrar_usuarios()

            case '3':
                clear_terminal()
                try:
                    usuario = int(input('Ingrese el ID del usuario: '))
                    data = buscar_usuario(usuario)

                    if data:
                        print(colored(f' \nUsuario: {data[0]} {data[1]} ', 'blue'))
                    else:
                        print('\n[!] No existe el Usuario.\n')

                except ValueError:
                    print(colored('\n[!] ID Invalida. Intente Nuevamente...'))

            case '4':
                clear_terminal()

                try:
                    usuario = int(input(colored("[+] Introduce el ID del usuario a editar: ", 'green')))

                    nombre_a, apellido_a, correo_a, telefono_a, salario_a = buscar_usuario(usuario)

                    nombre = input(colored('\n[+] Ingresa el nombre: ', 'grey'))
                    apellido = input(colored('[+] Ingresa el Apellido: ', 'grey'))
                    correo = input(colored('[+] Ingresa el Correo: ', 'grey'))
                    telefono = input(colored('[+] Ingresa el telefono: ', 'grey'))
                    salario = input(colored('[+] Ingresa el Salario: ', 'grey'))


                    nombre = nombre.strip() if nombre.strip() != "" else nombre_a
                    apellido = apellido.strip() if apellido.strip() != "" else apellido_a
                    correo = correo.strip() if correo.strip() != "" else correo_a
                    telefono = telefono.strip() if telefono.strip() != "" else telefono_a
                    salario = salario.strip() if salario.strip() != "" else salario_a

                    question = input('Quieres Cambiar la clave? S/N: ').upper()

                    if question == 'S':
                        psw = generate_psw()

                        datos = [nombre, apellido, correo, telefono, salario, psw]
                    else:
                        datos = [nombre, apellido, correo, telefono, salario]

                    if modificar_usuario(id_usuario=usuario, user=datos):
                        print(colored('\n[+] Usuario Modificado Con exito\n', 'green'))

                    else:
                        print(colored('\n[+] Error al Modificar el Usuario\n', 'red'))

                except ValueError:
                    print('ID invalido. Intente Nuevamente')

            case '5':
                clear_terminal()
                employee_id = int(input(colored('[+] Ingresa El ID del Usuario a Eliminar: ')))

                if buscar_usuario(employee_id):
                    if eliminar_usuario(employee_id):
                        print(colored('\n[+] Usuario Eliminado con Exito\n','green'))

                    else:
                        print(colored(f'\n[!] Error Para eliminar el usuario: {employee_id}\n'))

                else:
                    print(colored(f'[!] No Existe el Usuario {employee_id}'))

            case '6':
                return

            case _:
                clear_terminal()
                print('[+] Opcion Invalida. Intenta Nuevamente...')

if __name__ =='__main__':
    gestion_usuario()