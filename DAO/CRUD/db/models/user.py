class User:
    def __init__(self, cliente_id: int, nombre: str, correo: str, fecha_registro: str):
        self.cliente_id = cliente_id
        self.nombre = nombre
        self.correo = correo
        self.fecha_registro = fecha_registro

    def __repr__(self):
        return (
            f"User(cliente_id={self.cliente_id}, nombre='{self.nombre}', "
            f"correo='{self.correo}', fecha_registro='{self.fecha_registro}')"
        )