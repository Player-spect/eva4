from Presentacion.menu.main_menu import menu_principal
from login import login
import time


if __name__ == '__main__':
    user = None
    while True:
        if user:
            user = menu_principal()
        else:
            user = login()

            print(user)


