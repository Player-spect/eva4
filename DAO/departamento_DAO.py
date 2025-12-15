from DTO.Departamento import Departamento
from DAO.Conn import Connection
from dotenv import load_dotenv
from termcolor import colored
from Presentacion.menu.clear_terminal import clear_terminal
import os

load_dotenv()
host = os.getenv("DB_HOST")
user = os.getenv("DB_USER")
psw = os.getenv("DB_PASSWORD")
db = os.getenv("DB_NAME")

def registrar_departamento() -> bool:
    """Funcion para registrar Departamentos"""
    gerente_id = None
    while True:

        try:
            nombre_d = input(colored('\n[+] Ingrese el Nombre: ', 'gray')).strip()
            if not nombre_d:
                print(colored('[!] No puedes dejar el campo en blanco.','red'))
                continue
            gerente_id = input(colored('\n[+] Ingrese el id del gerente: ', 'gray'))
            gerente_id = int(gerente_id)
            if gerente_id < 0:
                continue
            break
        except ValueError:
            print('\n\n[!] ID invalido. Intente Nuevamente...\n')

    d = Departamento(nombre=nombre_d, gerente_id=gerente_id)
    conn = None
    try:
        conn = Connection(host=host, password=psw, db=db, user=user)
        query = """
        INSERT INTO ecotech_solutions.departamentos
        (nombre, gerente_id)
        VALUES (%s, %s)
        """
        params = (d.nombre, d.gerente_id)

        conn.execute_query(query=query, params=params)
        conn.commit()
        return True

    except Exception as x:
        if conn:
            conn.rollback()
        print(colored(f'[!] Error en la base de datos {x}', 'red'))
        return False

    finally:
        if conn:
            conn.disconnect()

def mostrar_departamentos() -> None:
    """Funcion para Mostrar Departamento"""
    conn = None
    try:
        conn = Connection(host=host, password=psw, db=db, user=user)
        query = """
        SELECT
            d.id,
            d.nombre,
            p.nombre,
            p.apellido
        FROM ecotech_solutions.departamentos d
        JOIN ecotech_solutions.empleados e ON d.gerente_id = e.id
        JOIN ecotech_solutions.personas p ON e.id = p.id;
        """

        cursor = conn.execute_query(query=query)
        data = cursor.fetchall()

        print(colored('\n[+] Listando Departamentos del sistema:\n', 'green'))

        for fila in data:
            print(colored(
                f'ID: {fila[0]} || Departamento: {fila[1]} || '
                f'Gerente: {fila[2]} {fila[3]}',
                'cyan'
            ))

    except Exception as e:
        print(colored(f'[!] Error en la base de datos {e}', 'red'))

    finally:
        if conn:
            conn.disconnect()

def buscar_departamento(name_department: str):
    """Buscar Departamento"""
    conn = None
    try:
        conn = Connection(host=host, password=psw, db=db, user=user)

        if name_department.isdigit():
            query = """
                    SELECT d.id, 
                           d.nombre, 
                           p.nombre, 
                           p.apellido
                    FROM ecotech_solutions.departamentos d
                             JOIN ecotech_solutions.empleados e ON d.gerente_id = e.id
                             JOIN ecotech_solutions.personas p ON e.id = p.id
                    WHERE d.nombre = %s;"""
            params = (int(name_department,))

        else:
            query = """
            SELECT
                d.id,
                d.nombre,
                p.nombre,
                p.apellido
            FROM ecotech_solutions.departamentos d
            JOIN ecotech_solutions.empleados e ON d.gerente_id = e.id
            JOIN ecotech_solutions.personas p ON e.id = p.id
            WHERE d.nombre = %s;"""

            params = (name_department ,)

        cursor = conn.execute_query(query=query, params=(params))
        data = cursor.fetchone()
        return data


    except Exception as x:
        print(colored(f'[!] Error en la base de datos {x}', 'red'))

    finally:
        if conn:
            conn.disconnect()

def modificar_departamento(id_departamento: int, departamento: tuple) -> bool:
    """Modificar un Departamento"""
    conn = None
    try:

        conn = Connection(host=host, password=psw, db=db, user=user)
        query = """
        UPDATE ecotech_solutions.departamentos
        SET nombre = %s, gerente_id = %s
        WHERE id = %s;"""
        params = (departamento[1], departamento[0], id_departamento)
        conn.execute_query(query=query, params=params)
        conn.commit()
        return True

    except Exception as x:
        if conn:
            conn.rollback()
            print(colored(f'[!] Error en la base de datos {x}', 'red'))
            return False

    finally:
        if conn:
            conn.disconnect()

def eliminar_departamento(id_departamento: int) -> bool:
    """Eliminar un departamento"""

    conn = None
    try:
        conn = Connection(host=host, password=psw, db=db, user=user)
        query = "DELETE FROM ecotech_solutions.departamentos WHERE id=%s"
        conn.execute_query(query=query, params=(id_departamento,))
        conn.commit()
        return True

    except Exception as x:
        print(colored(f'[!] Error en la base de datos {x}', 'red'))
        return False

    finally:
        if conn:
            conn.disconnect()