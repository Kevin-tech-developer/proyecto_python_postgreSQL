from models import post_model
from views import post_view

def create_post(title, content, author_id):
    new_post = post_model.create_post(title, content, author_id)
    print(new_post)
def show_posts():
    try:
        posts = post_model.read_post()
        if not posts:
            raise ValueError("no hay post registrados")
    except ValueError as e:
        print(f"{e}")
    except Exception as e:
        print(f"error inesperado: {e}")
    else:
        post_view.show_posts(posts)
        
def show_post(id):
    post = post_model.read_post_by_id(id)
    if post:
        post_view.show_post(post)
    else:
        print("post no encontrado")
        
def update_post(id):
    try:
        post = post_model.read_post_by_id(id)
        if not post:
            raise ValueError("post no encotrado")
    except ValueError as e:
        print(f"{e}")
    except Exception as e:
        print(f"error inesperado: {e}")
    else:
        post_model.update_post(id)
        print("post modificado exitosamente")

def delete_post(id):
    post_model.delete_post(id)
    print("post eliminado correctam")