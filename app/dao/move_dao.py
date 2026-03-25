from db import call_procedure

def create_move(customer_id, source_address_id, dest_address_id, move_date, est_cost, status):
    return call_procedure(
        "create_move",
        (customer_id, source_address_id, dest_address_id, move_date, est_cost, status)
    )

def get_moves_by_customer(customer_id):
    return call_procedure("get_moves_by_customer", (customer_id,))

def update_move(move_id, status, est_cost):
    return call_procedure("update_move", (move_id, status, est_cost))

def delete_move(move_id):
    return call_procedure("delete_move", (move_id,))
