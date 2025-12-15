from DTO.Usuario import Usuario
from DAO.Conn import Connection
from DTO.Hash import Hash
from dotenv import load_dotenv
from termcolor import colored

import os

load_dotenv()
host = os.getenv("DB_HOST")
username = os.getenv("DB_USER")
psw = os.getenv("DB_PASSWORD")
db= os.getenv("DB_NAME")

def generate_psw()->str:

    while True:
        psw = input('[+] Introduce la Contrassenia: ')
        new_password_val = input('[+] repite la  Contrassenia: ')

        if psw != new_password_val:
            print('\n[+] Las contrasennias no coinciden.\n')
        else:
            return psw

def registrar_usuario()-> bool:
    conn = None

    try:
        nombre = input(colored('[+] Ingresa el nombre: ', 'grey'))
        apellido = input(colored('[+] Ingresa el Apellido: ', 'grey'))
        correo = input(colored('[+] Ingresa el Correo: ', 'grey'))
        telefono = input(colored('[+] Ingresa el telefono: ', 'grey'))
        salario = input(colored('[+] Ingresa el Salario: ', 'grey'))
        password = generate_psw()

        u = Usuario(nombre, apellido, correo, telefono,salario, password)


        # modificar a la persona
        conn = Connection(host=host, user=username, password=psw, db=db)
        query = "INSERT INTO ecotech_solutions.personas(nombre, apellido, correo, telefono) VALUES (%s,%s,%s,%s)"
        params = (u.nombre, u.apellido, u.correo, u.telefono)
        conn.execute_query(query=query,params=params)

        id_generado = conn.cursor.lastrowid

        # modicar al Usuario
        query = "INSERT INTO ecotech_solutions.usuarios(id, clave) VALUES (%s,%s)"
        conn.execute_query(query=query, params=(id_generado, u.clave))

        conn.commit()
        return True

    except Exception as x:
        print(colored(f'[!] Error en la base de datos {x}','red'))
        return False

    finally:
        if conn:
            conn.disconnect()

def mostrar_usuarios() -> None:
    conn = None
    try:
        conn = Connection(host=host, user=username, password=psw, db=db)
        query = """SELECT p.id, p.nombre, p.apellido FROM ecotech_solutions.personas p
                JOIN ecotech_solutions.usuarios u ON p.id = u.id"""
        cursor = conn.execute_query(query=query)
        data = cursor.fetchall()

        print(colored('\n[+] Listando Usuarios del sistema:\n', 'green'))

        for fila in data:
            print(f'ID: {fila[0]} || Usuario: {fila[1]} {fila[2]}')

    except Exception as e:
        print(colored(f'Error en la base de datos: {e}', 'red'))

    finally:
        if conn:
            conn.disconnect()

def  buscar_usuario(name):
    conn = None
    try:
        conn = Connection(host=host, user=username, db=db, password=psw)
        query= """
               SELECT 
                   p.nombre,
                   p.apellido,
                   p.correo,
                   p.telefono,
                   e.salario,
                   u.acceso
                from ecotech_solutions.personas p
                   JOIN ecotech_solutions.empleados e ON p.id=e.id
                   JOIN ecotech_solutions.usuarios u ON u.id = p.id
               WHERE p.id = %s;"""
        cursor = conn.execute_query(query=query, params=(name,))
        data = cursor.fetchone()
        if data:
            return data
        else:
            return None

    except Exception as e:
        print(colored(f'[+] Error en la base de datos {e}', 'red'))

    finally:
        if conn:
            conn.disconnect()

def modificar_usuario(id_usuario, user:list):
    conn = None
    try:
        conn = Connection(host=host, password=psw, db=db, user=username)
        # modificar a la persona
        query = """
        UPDATE ecotech_solutions.personas SET nombre= %s, apellido = %s, correo=%s, telefono=%s WHERE id = %s"""
        params = (user[0], user[1], user[2], user[3], id_usuario)
        conn.execute_query(query=query, params=params)


        print(len(user))
        if len(user)==6:

            # modificar al user
            query = """
            UPDATE ecotech_solutions.usuarios
            SET clave=%s
            WHERE id = %s"""
            conn.execute_query(query=query, params=(user[5], id_usuario))
            conn.commit()
            return True

        else:
            conn.commit()
            return True

    except Exception as x:
        print(colored(f'[+] Error en la base de datos {x}', 'red'))
        return False

    finally:
        if conn:
            conn.disconnect()

def eliminar_usuario(id_to_delete):
    conn = Connection(host=host, password=psw, db=db,user=username)
    try:
        # Elimina a la persona
        query = "DELETE FROM ecotech_solutions.personas WHERE id=%s"
        conn.execute_query(query=query, params=id_to_delete, )

        # Eliminar al empleado
        query = 'DELETE FROM ecotech_solutions.usuarios WHERE id=%s'
        conn.execute_query(query=query, params=id_to_delete,)

        conn.commit()
        return True

    except Exception as x:
        print(colored(f'[+] Error en la base de datos. {x}','red'))
        return False

    finally:
        if conn:
            conn.disconnect()

if __name__ == '__main__':

    buscar_usuario('admin')

