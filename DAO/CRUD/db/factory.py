import os
import json
from dao.user_dao_sqlserver import UserDAOSQLServer
from dao.user_dao_excel import UserExcelDAO
from db.models.user import User

def get_dao_from_config(config_path="config.json"):
    # Ruta absoluta basada en la ubicación de este archivo
    base_dir = os.path.dirname(os.path.abspath(__file__))
    full_path = os.path.join(base_dir, config_path)

    with open(full_path, "r") as f:
        config = json.load(f)

    dao_type = config["dao_type"].lower()

    if dao_type == "sqlserver":
        sql_conf = config["sqlserver"]
        return UserDAOSQLServer(
            driver=sql_conf["driver"],
            server=sql_conf["server"],
            port=sql_conf["port"],
            database=sql_conf["database"],
            username=sql_conf["username"],
            password=sql_conf["password"],
            trusted_connection=sql_conf.get("trusted_connection", False)
        )

    elif dao_type=="excel":
        excel_conf=config["excel"]
        return UserExcelDAO(filepath=excel_conf["filepath"])
    else:
        raise ValueError(f"Tipo de DAO desconocido: {dao_type}")