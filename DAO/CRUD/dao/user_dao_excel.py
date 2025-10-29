import openpyxl
from db.models.user import User
from dao.user_dao_base import UserDAOBase
import os

class UserExcelDAO(UserDAOBase):
    def __init__(self, filepath:str):
        self.filepath=filepath
        self._ensure_workbook()
    
    def _ensure_workbook(self):
        if not os.path.exists(self.filepath):
            wb = openpyxl.Workbook()
            ws = wb.active
            ws.title = "Clientes"
            ws.append(["ClienteID", "Nombre", "Correo", "FechaRegistro"])
            wb.save(self.filepath)

    
    def add_user(self, user:User):
        wb=openpyxl.load_workbook(self.filepath)
        ws=wb["Clientes"]
        next_id=ws.max_row
        
        ws.append([next_id,user.nombre,user.correo,user.fecha_registro])
        wb.save(self.filepath)
        
    def get_all_user(self):
        wb=openpyxl.load_workbook(self.filepath)
        ws=wb["Clientes"]
        users=[]
        for row in ws.iter_rows(min_row=2,values_only=True):
            users.append(User(*row))
        return users