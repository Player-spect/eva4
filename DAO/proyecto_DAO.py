from DTO.Proyecto import Proyecto
from DAO.Conn import Connection
from dotenv import load_dotenv
from termcolor import colored
import os

load_dotenv()
host = os.getenv("DB_HOST")
user = os.getenv("DB_USER")
psw = os.getenv("DB_PASSWORD")
db = os.getenv("DB_NAME")

def registrar_proyecto( proyecto: Proyecto) -> bool:
        conn = None
        try:
            conn = Connection(host, user, psw, db)
            query = """
            INSERT INTO ecotech_solutions.proyectos
            (nombre, descripcion, fecha_inicio)
            VALUES (%s, %s, %s)
            """
            params = (proyecto.nombre,proyecto.descripcion,proyecto.fecha_inicio,
            )
            conn.execute_query(query=query, params=params)
            conn.commit()
            return True

        except Exception as x:
            conn.rollback()
            print(colored(f'[+] Error en la base de datos {x}', 'red'))
            return False

        finally:
            if conn:
                conn.disconnect()

def mostrar_proyectos() -> None:
        conn = None

        try:
            conn = Connection(host, user, psw, db)
            query = """
            SELECT id, nombre, descripcion, fecha_inicio
            FROM ecotech_solutions.proyectos;
            """

            cursor = conn.execute_query(query=query)
            data = cursor.fetchall()

            print(colored('\n[+] Listando Proyectos del sistema:\n', 'green'))

            for fila in data:
                print(colored(
                    f'ID: {fila[0]} || {fila[1]} || {fila[2]} || Fecha Inicio: {fila[3]}',
                    'cyan'
                ))

        except Exception as e:
            print(colored(f'[+] Error en la base de datos {e}', 'red'))

        finally:
            if conn:
                conn.disconnect()

def buscar_proyecto( id_proyecto: int):
        conn = None
        try:
            conn = Connection(host=host, password=psw, db=db, user=user)
            query = """
            SELECT id, nombre, descripcion, fecha_inicio
            FROM ecotech_solutions.proyectos
            WHERE id = %s;
            """

            cursor = conn.execute_query(query=query, params=(id_proyecto,))
            return cursor.fetchone()

        except Exception as x:
            print(colored(f'[+] Error en la base de datos {x}', 'red'))

        finally:
            if conn:
                conn.disconnect()

def modificar_proyecto( id_proyecto: int, proyecto: Proyecto) -> bool:
        conn = None
        try:
            conn = Connection(host, user, psw, db)
            query = """
            UPDATE ecotech_solutions.proyectos
            SET nombre=%s,
                descripcion=%s
            WHERE id = %s;
            """
            params = (proyecto.nombre,proyecto.descripcion,id_proyecto)

            conn.execute_query(query=query, params=params)
            conn.commit()
            return True

        except Exception as x:
            print(colored(f'[+] Error en la base de datos {x}', 'red'))
            return False

        finally:
            if conn:
                conn.disconnect()


def eliminar_proyecto( id_proyecto: int) -> bool:
        conn = None
        try:
            conn = Connection(host, user, psw, db)

            query = "DELETE FROM ecotech_solutions.proyectos WHERE id=%s"
            conn.execute_query(query=query, params=(id_proyecto,))

            conn.commit()
            return True

        except Exception as x:
            print(colored(f'[+] Error en la base de datos {x}', 'red'))
            return False

        finally:
            if conn:
                conn.disconnect()
