import oracledb
def get_connection():
    connection = oracledb.connect(
        user="HR",
        password="hr",
        dsn="ESSNOITREL003:1521/ORCLPDB"
    )
    return connection