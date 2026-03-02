import oracledb

def get_connection():
    connection = oracledb.connect(
    user="system",
    password="system",
    dsn="localhost/XE"
    )
    return connection
