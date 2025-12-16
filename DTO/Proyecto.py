class Proyecto:
    def __init__(self,nombre,descripcion,fecha_inicio= None,id_=None):
        self.id_proyecto = id_
        self.nombre = nombre
        self.descripcion = descripcion
        self.fecha_inicio = fecha_inicio
