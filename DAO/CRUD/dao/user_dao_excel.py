import openpyxl
from db.models.user import User
from dao.user_dao_base import UserDAOBase
import os

class UserExcelDAO(UserDAOBase):
    def __init__(self, filepath: str):
        self.filepath = filepath
        self._ensure_directory()
        self._ensure_workbook()

    def _ensure_directory(self):
        folder = os.path.dirname(self.filepath)
        if folder and not os.path.exists(folder):
            os.makedirs(folder)

    def _ensure_workbook(self):
        if not os.path.exists(self.filepath):
            wb = openpyxl.Workbook()
            ws = wb.active
            ws.title = "Clientes"
            ws.append(["ClienteID", "Nombre", "Correo", "FechaRegistro"])
            wb.save(self.filepath)
            wb.close()

    def add_user(self, user: User):
        wb = openpyxl.load_workbook(self.filepath)
        ws = wb["Clientes"] if "Clientes" in wb.sheetnames else wb.active

        for row in ws.iter_rows(min_row=2, values_only=True):
            if row[0] == user.cliente_id:
                wb.close()
                raise ValueError(f"El cliente_id {user.cliente_id} ya existe.")

        ws.append([user.cliente_id, user.nombre, user.correo, user.fecha_registro])
        wb.save(self.filepath)
        wb.close()

    def get_all_user(self):
        wb = openpyxl.load_workbook(self.filepath)
        ws = wb["Clientes"] if "Clientes" in wb.sheetnames else wb.active
        users = []

        for row in ws.iter_rows(min_row=2, values_only=True):
            users.append(User(*row))

        wb.close()
        return users

    def get_user_by_id(self, cliente_id):
        wb = openpyxl.load_workbook(self.filepath)
        ws = wb["Clientes"] if "Clientes" in wb.sheetnames else wb.active

        for row in ws.iter_rows(min_row=2, values_only=True):
            if row[0] == cliente_id:
                wb.close()
                return User(*row)

        wb.close()
        return None

    def update_user(self, cliente_id, user: User):
        wb = openpyxl.load_workbook(self.filepath)
        ws = wb["Clientes"] if "Clientes" in wb.sheetnames else wb.active

        for idx, row in enumerate(ws.iter_rows(min_row=2), start=2):
            if row[0].value == cliente_id:
                ws.cell(row=idx, column=2, value=user.nombre)
                ws.cell(row=idx, column=3, value=user.correo)
                ws.cell(row=idx, column=4, value=user.fecha_registro)
                wb.save(self.filepath)
                wb.close()
                return

        wb.close()
        raise ValueError(f"Usuario con ID {cliente_id} no encontrado.")

    def delete_user(self, cliente_id):
        wb = openpyxl.load_workbook(self.filepath)
        ws = wb["Clientes"] if "Clientes" in wb.sheetnames else wb.active

        for idx, row in enumerate(ws.iter_rows(min_row=2), start=2):
            if row[0].value == cliente_id:
                ws.delete_rows(idx)
                wb.save(self.filepath)
                wb.close()
                return

        wb.close()
        raise ValueError(f"Usuario con ID {cliente_id} no encontrado.")