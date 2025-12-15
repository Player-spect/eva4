from DTO.Empleado import Empleado
from DAO.Conn import Connection
from dotenv import load_dotenv
from termcolor import colored
import os

load_dotenv()
host = os.getenv("DB_HOST")
user = os.getenv("DB_USER")
psw = os.getenv("DB_PASSWORD")
db= os.getenv("DB_NAME")


def registrar_empleado() -> bool:
    conn = None
    try:
        nombre = input(colored('[+] Ingresa el nombre: ','grey'))
        apellido = input(colored('[+] Ingresa el Apellido: ','grey'))
        correo = input(colored('[+] Ingresa el Correo: ','grey'))
        telefono = input(colored('[+] Ingresa el telefono: ','grey'))
        date = input(colored('[+] Ingresa la fecha de contrato: ','grey'))
        salario = input(colored('[+] Ingresa el Salario: ','grey'))

        e=Empleado(nombre,apellido, correo, telefono, date, salario)

        conn = Connection(host,user,psw,db)
        query_p = "INSERT INTO ecotech_solutions.personas (nombre, apellido, correo, telefono) VALUES (%s, %s, %s, %s)"
        conn.execute_query(query=query_p, params=(e.nombre, e.apellido, e.correo, e.telefono))

        id_generado = conn.cursor.lastrowid # Almacenar el Id de la persona para luego agregar al empleado

        query = "INSERT INTO ecotech_solutions.empleados (id, fecha_contrato, salario) VALUES (%s, %s, %s)"
        conn.execute_query(query=query, params=(id_generado, e.fecha_contrato, e.salario))
        conn.commit()
        return True

    except Exception as x:
        conn.rollback()
        print(colored(f'[+] Error en la base de datos {x}','red'))
        return False

    finally:
        if conn:
            conn.disconnect()

def mostrar_empleados() -> None:
    conn = None

    try:
        conn = Connection(host,user, psw, db)
        query = """
        SELECT
        p.nombre,
        p.apellido,
        p.telefono,
        e.fecha_contrato,
        e.salario,
        d.nombre
        FROM ecotech_solutions.personas p
            JOIN ecotech_solutions.empleados e ON p.id = e.id
            JOIN ecotech_solutions.departamentos d ON e.departamento_id = d.id;
        """
        cursor = conn.execute_query(query=query)
        data = cursor.fetchall()

        print(colored('\n[+] Listando Empleados del sistema:\n\n','green'))

        for fila in data:
            print(colored(f'Empleado: {fila[0]} {fila[1]} || Telefono: {fila[2]} || Fecha Contrato: {fila[3]} ||  Salario: {fila[4]} || Departamento: {fila[5]}','gray'))

    except Exception as e:
        print(colored(f'[+] Error en la base de datos {e}','red'))

    finally:
        if conn:
            conn.disconnect()

def buscar_empleados(id_buscar:int):
    conn = None
    try:
        conn = Connection(host=host, password=psw, db=db, user=user)
        query = """
        SELECT
            p.nombre,
            p.apellido,
            p.telefono,
            e.fecha_contrato,
            e.salario,
            d.nombre
        FROM ecotech_solutions.personas p
                 JOIN ecotech_solutions.empleados e ON p.id = e.id
                 Left JOIN ecotech_solutions.departamentos d ON e.departamento_id = d.id
        WHERE e.id = %s;"""


        cursor = conn.execute_query(query=query, params=(id_buscar,))
        data = cursor.fetchone()
        return data
    except Exception as x:
        print(colored(f'[+] Error en la base de datos {x}','red'))

    finally:
        if conn:
            conn.disconnect()


def modificar_empleado(id_empleado:int, empleado:tuple) -> bool: # recibe el empleado Nuevo
    conn = None
    try:
        conn = Connection(host=host, password=psw, db=db, user=user)
        # modificar a la persona
        query = """
        UPDATE ecotech_solutions.personas
        SET nombre= %s, apellido = %s, correo=%s, telefono=%s
        WHERE id = %s"""
        params = (empleado[0], empleado[1], empleado[2], empleado[3], id_empleado)
        conn.execute_query(query=query, params=params)
        print('a')

        # modificar al empleado
        query = """
        UPDATE ecotech_solutions.empleados
        SET salario=%s
        WHERE id = %s"""
        params = (empleado[4], id_empleado)
        conn.execute_query(query=query, params=params)
        print('b')
        conn.commit()
        return True

    except Exception as x:
        conn.rollback()
        print(colored(f'[+] Error en la base de datos {x}', 'red'))
        return False

    finally:
        if conn:
            conn.disconnect()

def eliminar_empleado(id_to_delete):
    conn = Connection(host=host, password=psw, db=db,user=user)
    try:
        # Elimina a la persona
        query = "DELETE FROM ecotech_solutions.personas WHERE id=%s"
        conn.execute_query(query=query, params=(id_to_delete,) )

        # Eliminar al empleado
        query = 'DELETE FROM ecotech_solutions.empleados WHERE id=%s'
        conn.execute_query(query=query, params=(id_to_delete,))

        conn.commit()
        return True

    except Exception as x:
        print(colored(f'[+] Error en la base de datos. {x}','red'))
        return False

    finally:
        if conn:
            conn.disconnect()

if __name__ == '__main__':
    registrar_empleado()
