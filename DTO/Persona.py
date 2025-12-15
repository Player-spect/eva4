class Persona:
    def __init__(self,nombre,apellido,correo,telefono, id=None):
        self.id= id
        self.nombre= nombre
        self.apellido = apellido
        self.correo = correo
        self.telefono= telefono

    def __str__(self):
        return f"{self.id}- {self.nombre} {self.apellido}"