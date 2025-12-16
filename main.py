from Presentacion.menu.main_menu import menu_principal
from DAO.sistema_DAO import registrar_horas
from login import login


if __name__ == '__main__':
    user = None
    while True:
        if user:
            if user[6] == 'administrador':
                user = menu_principal()
            else:
                registrar_horas()
                user= None
        else:
            user = login()
