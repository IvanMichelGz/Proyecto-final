import pyodbc
from db.models.user import User
from dao.user_dao_base import UserDAOBase

class UserDAOSQLServer(UserDAOBase):
    def __init__(self, driver, server, port, database, username, password, trusted_connection=False):
        conn_str = (
            f"DRIVER={{{driver}}};"
            f"SERVER={server},{port};"
            f"DATABASE={database};"
            f"UID={username};"
            f"PWD={password};"
            f"Trusted_Connection={'yes' if trusted_connection else 'no'};"
        )
        self.conn = pyodbc.connect(conn_str)
        self._create_table()

    def _create_table(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            IF NOT EXISTS (
                SELECT * FROM sysobjects WHERE name='Clientes' AND xtype='U'
            )
            CREATE TABLE Clientes (
                ClienteID INT IDENTITY(1,1) PRIMARY KEY,
                Nombre NVARCHAR(255) NOT NULL,
                Correo NVARCHAR(255) UNIQUE NOT NULL,
                FechaRegistro DATE NOT NULL DEFAULT GETDATE()
            )
        ''')
        self.conn.commit()
    
    def add_user(self, user: User):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO Clientes (Nombre, Correo, FechaRegistro) VALUES (?, ?, ?)",
            (user.nombre, user.correo, user.fecha_registro)
        )
        self.conn.commit()

    def get_all_user(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM Clientes")
        rows = cursor.fetchall()
        return [User(*row) for row in rows]
    
    def update_user(self, user_id: int, user: User):
        cursor = self.conn.cursor()
        cursor.execute(
            "UPDATE Clientes SET Nombre = ?, Correo = ?, FechaRegistro = ? WHERE ClienteID = ?",
            (user.nombre, user.correo, user.fecha_registro, user_id)
        )
        self.conn.commit()
    
    def delete_user(self, user_id: int):
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM Clientes WHERE ClienteID = ?", (user_id,))
        self.conn.commit()
        
    def get_user_by_id(self, user_id: int):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM Clientes WHERE ClienteID = ?", (user_id,))
        row = cursor.fetchone()
        return User(*row) if row else None