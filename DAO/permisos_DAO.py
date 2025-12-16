from DAO.Conn import Connection
from termcolor import colored
from config import DB_CONF

def asignar_permisos(user_id, permiso)-> bool:
    conn=None
    try:
        if 0 < permiso <3:
            permiso = 'empleado' if permiso==1 else 'administrador'
        else:
            print(colored('[!] Permiso Inexistente'))
            return False

        conn = Connection(**DB_CONF)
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

        conn = Connection(**DB_CONF)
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