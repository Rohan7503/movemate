from db import call_procedure

def create_customer(name, email, phone, st_no, st_name, town, zip):
    return call_procedure(
        "create_customer",
        (name, email, phone, st_no, st_name, town, zip)
    )

def get_customer_by_id(customer_id):
    return call_procedure("get_customer_by_id", (customer_id,))

def get_customer_by_email(email):
    return call_procedure("get_customer_by_email", (email,))

def update_customer(customer_id, phone, st_no, st_name, town, zip):
    return call_procedure("update_customer", (customer_id, phone, st_no, st_name, town, zip))

def delete_customer(customer_id):
    return call_procedure("delete_customer", (customer_id,))
