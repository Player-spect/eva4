from DTO.Usuario import Usuario
from DAO.Conn import Connection
from DTO.Hash import Hash
from config import DB_CONF
from termcolor import colored


def generate_psw()->str:
    while True:
        psw = input('[+] Introduce la Contrassenia: ')
        new_password_val = input('[+] repite la  Contrassenia: ')

        if psw != new_password_val:
            print('\n[+] Las contraseñas no coinciden.\n')
        else:
            return Hash().hash_text(psw)


def registrar_usuario()-> bool:
    conn = None
    try:
        conn = Connection(**DB_CONF)

        nombre = input(colored('[+] Ingresa el nombre: ', 'grey'))
        apellido = input(colored('[+] Ingresa el Apellido: ', 'grey'))
        correo = input(colored('[+] Ingresa el Correo: ', 'grey'))
        telefono = input(colored('[+] Ingresa el telefono: ', 'grey'))

        password = generate_psw()
        u = Usuario(nombre, apellido, correo, telefono, password)

        # Insertar en Persona
        conn = Connection(**DB_CONF)
        query = "INSERT INTO ecotech_solutions.personas(nombre, apellido, correo, telefono) VALUES (%s,%s,%s,%s)"
        params = (u.nombre, u.apellido, u.correo, u.telefono)
        conn.execute_query(query=query,params=params)

        id_generado = conn.cursor.lastrowid

        # Insertar en Usuario
        query = "INSERT INTO ecotech_solutions.usuarios(id, clave) VALUES (%s,%s)"
        conn.execute_query(query=query, params=(id_generado, password))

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
        conn = Connection(**DB_CONF)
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
        conn = Connection(**DB_CONF)
        es_id = isinstance(name, int) or (isinstance(name, str) and name.isdigit())
        if es_id:
            name = int(name)
            query= """
               SELECT 
                   p.nombre,
                   p.apellido,
                   p.correo,
                   p.telefono,
                   e.salario,
                   u.clave,
                   a.acceso
                from ecotech_solutions.personas p
                   LEFT JOIN ecotech_solutions.empleados e ON p.id=e.id
                    JOIN ecotech_solutions.usuarios u ON u.id = p.id
                   LEFT JOIN ecotech_solutions.permisos_usuario a ON a.usuario_id=  u.id
               WHERE p.id = %s;"""
        else:
            query= """
                   SELECT
                       p.nombre,
                       p.apellido,
                       p.correo,
                       p.telefono,
                       e.salario,
                       u.clave,
                       a.acceso
                   from ecotech_solutions.personas p
                            LEFT JOIN ecotech_solutions.empleados e ON p.id=e.id
                            JOIN ecotech_solutions.usuarios u ON u.id = p.id
                            Left JOIN ecotech_solutions.permisos_usuario a ON a.usuario_id=  u.id
                   WHERE p.nombre = %s;"""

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
        conn = Connection(**DB_CONF)
        # modificar a la persona
        query = """
        UPDATE ecotech_solutions.personas SET nombre= %s, apellido = %s, correo=%s, telefono=%s WHERE id = %s"""
        params = (user[0], user[1], user[2], user[3], id_usuario)
        conn.execute_query(query=query, params=params)

        if len(user)==5:

            # modificar al user
            query = """
            UPDATE ecotech_solutions.usuarios
            SET clave=%s
            WHERE id = %s"""
            conn.execute_query(query=query, params=(user[4], id_usuario))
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
    conn = Connection(**DB_CONF)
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

    buscar_usuario('pepe')

