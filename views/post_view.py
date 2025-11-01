from prettytable import PrettyTable

def show_posts(posts):
    table = PrettyTable()
    table.field_names = ["ID POST", "TITULO", "CONTENIDO", "NOMBRE AUTOR", "APELLIDO AUTOR", "ID AUTOR"]
    for post in posts:
        table.add_row([post["id"], post["title"], post["content"], post["author_name"], post["author_last_name"], post["user_id"]])
    print(table)  
    
def show_post(post):
    table = PrettyTable()
    table.field_names = ["ID POST", "TITULO", "CONTENIDO", "NOMBRE AUTOR", "APELLIDO AUTOR", "ID AUTOR"]
    table.add_row([post["id"], post["title"], post["content"], post["author_name"], post["author_last_name"], post["user_id"]])
    print(table) 