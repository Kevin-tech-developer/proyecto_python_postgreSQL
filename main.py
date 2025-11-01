from controller import user_controller, post_contoller
from database import db_instance
import os

if __name__ == "__main__":
    def main_menu():
        while True:
            print("\n---------menu usuarios------------")
            print("1. crear usuario")
            print("2. mostrar todos los usuarios")
            print("3. mostrar usuario por id")
            print("4. modificar usuario por id")
            print("5. eleminar usuario por id")
            
            print("\n----------menu post----------------")
            print("6. crear post")
            print("7. mostrar todos los post")
            print("8. mostrar post por id")
            print("9. modificar post por id")
            print("10. eliminar post por id")
            
            print("\n0. Salir")
            opcion = input("selecione una opcion: ")
            os.system("cls" if os.name == "nt" else "clear")
            
            if opcion == "1":
                name = input("ingrese el nombre del usuario: ")
                last_name = input("ingrese el apellido del usuario: ")
                email = input("ingrese el email del suario: ")
                password = input("ingrese la contraseña del usuario: ")
                user_controller.create_user(name, last_name, email, password)
            
            elif opcion == "2":
                user_controller.show_users()
            elif opcion == "3":
                user_id = input("ingrese el id del usuario: ")
                user_controller.show_user(user_id)
            elif opcion == "4":
                user_id = input("ingrese el id del usuario a modificar:")
                user_contoller.update_user(user_id)
            elif opcion == "5":
                user_id = input("ingrese el id del usuario a eliminar: ")
                user_controller.delete_user(user_id) 
            elif opcion == "6":
                title = input("ingrese el titulo del post: ")
                content = input("ingrese el contenido del post: ")
                id = input("ingrese el id del autor: ")  
                post_contoller.create_post(title, content, id)
            elif opcion == "7":
                post_contoller.show_posts()
            elif opcion == "8":
                id = input("ingrese el id del post: ")
                post_contoller.show_post(id)
            elif opcion == "9":
                id = input("ingrese el id del post a modificar: ")
                post_contoller.update_post(id)
            elif opcion == "10":
                id = input("ingrese el id del post a eliminar: ")
                post_contoller.delete_post(id)
            elif opcion == "0":
                print("saliendo del menu general")
                db_instance.close_connection()
                break
            else:
                print("opcion invalida digitela nuevamente")
                
    main_menu()
    
    