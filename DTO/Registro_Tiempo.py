class RegistrarTiempo:
    def init(self,id,empleado,proyecto,fecha,horas_trabajadas,descripcion):
        self.id = id
        self.empleado_id = empleado
        self.proyecto_id = proyecto
        self.fecha = fecha
        self.horas_trabajadas = horas_trabajadas
        self.descripcion = descripcion

    def str(self):
        return f"Registro {self.id} | Empleado: {self.empleado_id} | Proyecto: {self.proyecto_id} | {self.fecha} | {self.horas_trabadas}horas"