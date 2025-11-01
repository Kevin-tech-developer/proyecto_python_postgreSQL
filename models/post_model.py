from database import conn, cur
import os

class Post:
    def __init__(self, title:str, content:str, user_id:str):
        self.title = title
        self.content = content
        self.user_id = user_id 
        
    def __str__(self):
        return f"""
            post creado exitosamente
            titulo: {self.title}
            contenido: {self.content}
        """
    
def create_post(title:str, content:str, user_id:int):
    new_post = Post(title, content, user_id)
    query = """
        INSERT INTO posts (title, content, user_id)
        VALUES(%s, %s, %s)
        """
    values = (title, content, user_id)
    cur.execute(query, values)
    conn.commit()
    os.system("cls" if os.name == "nt" else "clear")
    return new_post

def read_post():
   query = "SELECT p.id, p.title, p.content, u.name AS author_name, u.last_name AS author_last_name, u.id AS user_id FROM posts p INNER JOIN users u ON p.user_id = u.id"
   cur.execute(query)
   posts = cur.fetchall()
   return posts

def read_post_by_id(post_id):
    query = """
        SELECT 
            p.id,
            p.title,
            p.content,
            u.name AS author_name,
            u.last_name AS author_last_name,
            u.id AS user_id
        FROM posts p 
        INNER JOIN users u ON p.user_id = u.id
        WHERE p.id = %s
        """
    values = (post_id ,)
    cur.execute(query , values)
    post = cur.fetchone()
    return post

def update_post(id):
    post = read_post_by_id(id)
    title = input("ingrese el nuevo titulo (presione ENTER para no modificar): ") or post["title"]
    content = input("ingrese el nuevo contenido (presione ENTER para no modificar): ") or post["content"]
    
    query = "UPDATE posts SET title = %s, content = %s WHERE id = %s"
    values= (title, content, id)
    cur.execute(query, values)
    conn.commit()
    
def delete_post(id):
    query = "DELETE FROM posts WHERE id = %s"
    cur.execute(query, (id,))
    conn.commit()
    
    