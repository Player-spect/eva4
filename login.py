from termcolor import colored
from DAO.usuario_DAO import buscar_usuario
from DTO.Hash import Hash
from Presentacion.menu.clear_terminal import clear_terminal

def login():
    hash = Hash()
    clear_terminal()
    print(f'\n{'='*30}\n{'LOGIN':^30}\n{'='*30}\n')

    username = input(colored('[+] Nombre de Usuario: ', 'gray'))
    password = input(colored('[+] Contrasennia: ','gray'))
    user = buscar_usuario(username)

    if not user:
        print(colored('[!] Usuario No registrado'))
        return None

    #validar password
    if hash.hash_validation(password, user[5]):
        print(colored(f'\n[+] Bienvenido "{username}"\n','green'))
        return user

    else:
        print(colored('[+] Usuario o contraseña Incorrectas','red'))
        return None

if __name__ == '__main__':
    login()