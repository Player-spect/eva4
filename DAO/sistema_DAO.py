from DAO.Conn import Connection
from dotenv import load_dotenv
from termcolor import colored
import os

load_dotenv()
host = os.getenv("DB_HOST")
user = os.getenv("DB_USER")
psw = os.getenv("DB_PASSWORD")
db = os.getenv("DB_NAME")

def asignar_empleado_departamento():
    conn = None
    try:
        id_empleado = int(input("ID del empleado: "))
        id_departamento = int(input("ID del departamento: "))

        conn = Connection(host, user, psw, db)
        query = """
        UPDATE ecotech_solutions.empleados
        SET departamento_id = %s
        WHERE id = %s;
        """
        conn.execute_query(query=query, params=(id_departamento, id_empleado))
        conn.commit()

        print(colored("Empleado asignado al departamento correctamente", "green"))

    except Exception as x:
        if conn:
            conn.rollback()
        print(colored(f"Error: {x}", "red"))

    finally:
        if conn:
            conn.disconnect()


def quitar_empleado_departamento():
    conn = None
    try:
        id_empleado = int(input("ID del empleado: "))

        conn = Connection(host, user, psw, db)
        query = """
        UPDATE ecotech_solutions.empleados
        SET departamento_id = NULL
        WHERE id = %s;
        """
        conn.execute_query(query=query, params=(id_empleado,))
        conn.commit()

        print(colored("Empleado quitado del departamento correctamente", "green"))

    except Exception as x:
        if conn:
            conn.rollback()
        print(colored(f"Error: {x}", "red"))

    finally:
        if conn:
            conn.disconnect()

def asignar_empleado_proyecto(id_empleado: int, id_proyecto: int) -> bool:
    conn = None
    try:
        conn = Connection(host, user, psw, db)
        query = """
        INSERT INTO emp_pro (id_empleado, id_proyecto)
        VALUES (%s, %s)
        """
        conn.execute_query(query=query, params=(id_empleado, id_proyecto))
        conn.commit()
        return True

    except Exception as e:
        print(colored(f"[+] Error al asignar proyecto: {e}", "red"))
        return False

    finally:
        if conn:
            conn.disconnect()
def quitar_empleado_proyecto(id_empleado: int, id_proyecto: int) -> bool:
    conn = None
    try:
        conn = Connection(host, user, psw, db)

        query = """
        DELETE FROM emp_pro
        WHERE id_empleado = %s AND id_proyecto = %s
        """
        conn.execute_query(query=query, params=(id_empleado, id_proyecto))
        conn.commit()
        return True

    except Exception as e:
        print(colored(f"[+] Error al quitar proyecto: {e}", "red"))
        return False

    finally:
        if conn:
            conn.disconnect()

def registrar_horas():
    conn = None
    try:
        conn = Connection(host, user, psw, db)

        while True:
            id_empleado = int(input("ID del empleado: "))
            id_proyecto = int(input("ID del proyecto: "))
            fecha = input("Fecha (YYYY-MM-DD): ")
            horas = int(input("Horas trabajadas: "))
            descripcion = input("Descripción del trabajo: ")

            query = """
            INSERT INTO ecotech_solutions.registros_tiempo
            (empleado_id, proyecto_id, fecha, horas, descripcion)
            VALUES (%s, %s, %s, %s, %s);
            """
            conn.execute_query(
                query=query,
                params=(id_empleado, id_proyecto, fecha, horas, descripcion)
            )
            conn.commit()

            print(colored("Horas registradas correctamente", "green"))

            continuar = input("¿Desea registrar otro proyecto? (si/no): ").lower()
            if continuar != "si":
                break

    except Exception as x:
        if conn:
            conn.rollback()
        print(colored(f"Error: {x}", "red"))

    finally:
        if conn:
            conn.disconnect()

