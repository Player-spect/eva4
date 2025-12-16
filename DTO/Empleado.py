from DTO.Persona import Persona

class Empleado(Persona):
    def __init__(self,nombre,apellido,correo,telefono,fecha_contrato,salario,id_departamento=None):
        super().__init__(nombre,apellido,correo,telefono, id=None)
        self.fecha_contrato= fecha_contrato
        self.salario= salario
        self.id_departamento= id_departamento
