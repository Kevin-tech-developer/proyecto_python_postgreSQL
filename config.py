##BaseSettiings, clas e de Pydantic diseñada para manejar configuracion basada en el entorno
from pydantic_settings import BaseSettings

class Settings(BaseSettings): #hereda
    database_hostname:str
    database_port:str
    database_password:str
    database_name:str
    database_username:str
    
    class Config: #esta clas einterna le dice a Pydantic que busque las variables en el archivo .env(en el mismo directorio)
        env_file = '.env'

#crea una instancia de la clase para cargar los valores desde .env y los valida       
settings = Settings()