from DTO.Persona import Persona

class Empleado(Persona):
    def __init__(self,nombre,apellido,correo,telefono,fecha_contrato,salario,id_departamento=None):
        super().__init__(nombre,apellido,correo,telefono, id=None)
        self.fecha_contrato= fecha_contrato
        self.salario= salario
        self.id_departamento= id_departamento

    def str(self):
        dep = self.id_departamento if self.id_departamento is not None else "No tiene departamento"
        return f"Empleado {self.id}- {self.nombre} {self.apellido}| Departamento: {dep}| ${self.salario}"