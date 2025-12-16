from DAO.Conn import Connection
from DAO.empleado_DAO import mostrar_empleados
from DAO.departamento_DAO import mostrar_departamentos
from DAO.proyecto_DAO import mostrar_proyectos
from termcolor import colored
from config import DB_CONF
import datetime

def asignar_empleado_departamento():
    conn = None
    try:
        mostrar_empleados()
        id_empleado = int(input("ID del empleado: "))
        mostrar_departamentos()
        id_departamento = int(input("ID del departamento: "))

        conn = Connection(**DB_CONF)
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
        mostrar_empleados()
        id_empleado = int(input("ID del empleado: "))

        conn = Connection(**DB_CONF)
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
        conn = Connection(**DB_CONF)
        query = """
        INSERT INTO ecotech_solutions.emp_pro (id_empleado, id_proyecto)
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
        conn = Connection(**DB_CONF)

        query = """
        DELETE FROM ecotech_solutions.emp_pro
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
        conn = Connection(**DB_CONF)

        while True:
            id_empleado = int(input("ID del empleado: "))
            mostrar_proyectos()
            id_proyecto = int(input("ID del proyecto: "))
            horas = int(input("Horas trabajadas: "))
            descripcion = input("Descripción del trabajo: ")

            fecha = datetime.date.today()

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

            print(colored("[+] Horas registradas correctamente", "green"))

            continuar = input("[+] ¿Desea registrar horas en otro proyecto? (si/no): ").lower()
            if continuar != "si":
                break

    except Exception as x:
        if conn:
            conn.rollback()
        print(colored(f"Error: {x}", "red"))

    finally:
        if conn:
            conn.disconnect()

