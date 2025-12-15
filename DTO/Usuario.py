from DTO.Persona import Persona
class Usuario(Persona):
    def __init__(self, nombre, apellido, correo,telefono, clave,id=None ):
        super().__init__(nombre,apellido,correo,telefono,id)
        self.clave = clave
        self.accesos = []

