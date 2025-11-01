from prettytable import PrettyTable

def show_users(users):
    table = PrettyTable()
    table.field_names = ["ID", "Name", "Last Name", "Email"]
    for user in users:
        table.add_row([user["id"], user["name"], user["last_name"], user["email"]])
    print(table)
    
def show_user(user):
    """mostrar los datos de un user"""
    table = PrettyTable()
    table.field_names = ["ID", "NAME", "LAST NAME", "EMAIL"]
    table.add_row([user["id"], user["name"], user["last_name"], user["email"]])
    print(table)