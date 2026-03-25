from db import call_procedure

def create_login(username, password, customer_id):
    return call_procedure("create_login", (username, password, customer_id))

def validate_login(username):
    return call_procedure("validate_login", (username,))
