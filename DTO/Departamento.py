class Departamento:
    def __init__(self,nombre,gerente_id, id=''):
        self.id_departamento = id
        self.nombre = nombre
        self.gerente_id = gerente_id
        self.empleados = []