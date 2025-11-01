from models import user_model
from views import user_view

def create_user(name, last_name, email, password):
    new_user = user_model.create_user(name, last_name, email, password)
    print(new_user)
    
def show_users():
    users = user_model.read_users()
    if users:
        user_view.show_users(users)
    else:
        print("no hay usuarios registrados")
        
def show_user(id):
    user = user_model.read_user_by_id(id)
    if user:
        user_view.show_user(user)
    else:
        print("usuario no encontrado")
    
def update_user(id):
    try: 
        user = user_model.read_user_by_id(id)
        if not user:
            raise ValueError("usuario no encontrado")
    except ValueError as e:
        print(f"{e}")
    except Exception as e:
        print(f"error inesperado: {e}")
    else:
        user_model.update_user_by_id(id)
        print("usuario modificado exitosamente")
    
def delete_user(id):
    user_model.delete_user(id)
    print("usuario eliminado exitosamente")

