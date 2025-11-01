import psycopg #biblioteca para conectarse y comunicarse a la base de datos
from psycopg.rows import dict_row ##funcion para convertir los datos de coneccion de psycopg de tuplas a dict
import time
from config import settings

class DatabaseSingleton:
    __instance = None
    
    def __new__(cls):
        if cls.__instance is None:
            cls.__instance = super().__new__(cls)
            cls.__instance.conn, cls.__instance.cur = cls.db_connect()
        return cls.__instance
            
    @staticmethod
    def db_connect():
        """establece la conexion a la base de datos y devuelve el bjeto de conexion"""
        while True:
            try:
                conn = psycopg.connect( #creo la conexion utilizando el archivo config
                    host=settings.database_hostname,
                    dbname=settings.database_name,
                    user=settings.database_username,
                    password=settings.database_password,
                    port=settings.database_port,
                    row_factory=dict_row
                )
                print("conexion a la base de datos exitosa")
                return conn, conn.cursor() #retorna la conexion y el cursor(el que me permite interactuar con la base de datos(SELECT, UPDATE,INSERT,ETC))
            except Exception as e:
                print(f"conexion a la base de datos fallida. error: {e}")
                time.sleep(2)
    
    @staticmethod
    def close_connection():
        if conn and not conn.closed:
            conn.close()
            print("conexion a la base de datos cerrada")
            
db_instance = DatabaseSingleton()
conn = db_instance.conn
cur = db_instance.cur
            