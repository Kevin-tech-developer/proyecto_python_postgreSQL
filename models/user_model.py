from database import conn, cur
import os

class User:
    def __init__(self, name:str, last_name:str, email:str, password:str):
        self.name = name
        self.last_name = last_name
        self.email = email
        self.__password = password
        
    def get_password(self):
        return self.__password
    
    def set_password(self, new_password:str):
        self.__password = new_password
        return self.__password
    
    def __str__(self):
        return f"""
        Usuario creado ecitosamente
        nombre: {self.name} {self.last_name}
        email: {self.email}
    """
    
##########CRUD#############
def create_user(name:str, last_name:str, email:str, password:str) -> User:
    new_user = User(name, last_name, email, password)
    query = """
        INSERT INTO users (name, last_name, email, password)
        VALUES(%s, %s, %s, %s) """
    values = (new_user.name, new_user.last_name, new_user.email, new_user.get_password())
    cur.execute(query, values)
    conn.commit()
    os.system("cls" if os.name == "nt" else "clear")
    return new_user
    
def read_users():
    query = "SELECT * FROM users"
    cur.execute(query)
    users = cur.fetchall()
    return users
    
def read_user_by_id(user_id):
    query = "SELECT * FROM users WHERE id = %s"
    cur.execute(query, (user_id,))
    user = cur.fetchone()
    return user
    
def update_user_by_id(id):
    user = read_user_by_id(id)
    
    name = inpur("ingrese el nuevo nombre(preione ENTER para no modificar): ") or user["name"]
    last_mame = input("ingrese el nuevo apellido (presione ENTER para no modificar): ") or user["last_mame"]
    email = input("ingere el nuevo email (presione Enter para no modificar): ") or user["email"]
    password = input("ingrese la nueva contraseña (presione ENTER para no modificar): ") or user["password"]
    
    query = "UPDATE users SET name = %s, last_name = %s, email = %s, password = %s WHERE id = %s"
    values = (name, last_name, email, password, id)
    cur.execute(query, values)
    conn.commit()
    #if conn.closed == False:
    #    conn.clse()
    
def delete_user(id):
    query = "DELETE FROM users WHERE id = %s"
    values = (id,)
    cur.execute(query, values)
    conn.commit()