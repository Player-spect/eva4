from DAO.Conn import Connection
from dotenv import load_dotenv
from termcolor import colored
import os

load_dotenv()
host = os.getenv("DB_HOST")
user = os.getenv("DB_USER")
psw = os.getenv("DB_PASSWORD")
db = os.getenv("DB_NAME")

def asignar_permisos(user_id, permiso)-> bool:
    conn=None
    try:
        if 0 < permiso <3:
            permiso = 'empleado' if permiso==1 else 'administrador'
        else:
            print(colored('[!] Permiso Inexistente'))
            return False

        conn = Connection(host=host, user=user, password=psw, db=db)
        query= "INSERT INTO ecotech_solutions.permisos_usuario(usuario_id, acceso) VALUES(%s,%s)"
        conn.execute_query(query=query, params=(user_id, permiso))
        conn.commit()
        return True

    except Exception as e:
        conn.rollback()
        print(colored(f'[+] Error en la base de datos: {e}','red'))
        return False

    finally:
        if conn:
            conn.disconnect()

def quitar_permisos(user_id, permiso):
    conn = None
    try:
        # validar Permiso
        if 0 < permiso <3:
            permiso = 'empleado' if permiso==1 else 'administrador'
        else:
            print(colored('[!] Permiso Inexistente'))
            return False

        conn = Connection(host=host, user=user, password=psw, db=db)
        query="SELECT * FROM ecotech_solutions.permisos_usuario WHERE acceso = %s"
        cursor = conn.execute_query(query=query, params=(permiso,))
        data = cursor.fetchone()

        if data:
            # Eliminar el permiso
            query = "DELETE FROM ecotech_solutions.permisos_usuario WHERE usuario_id = %s"
            conn.execute_query(query=query, params=(user_id,))
            conn.commit()
            return True
        else:
            print('[+] El usuario no tiene el ROL')
            return False

    except Exception as e:
        conn.rollback()
        print(colored(f'[+] Error en la base de datos: {e}', 'red'))
        return False

    finally:
        if conn:
            conn.disconnect()


def mostrar_permisos()-> None:
    print('\n[+] Listando Roles:\n\n[+] 1.- Empleado\n[+] 2.- Administrador')

if __name__ == '__main__':
    quitar_permisos(2,'administrador')
    #mostrar_permisos()i