from db import call_procedure

def create_item(box_id, item_name, category, value, quantity):
    return call_procedure(
        "create_item",
        (box_id, item_name, category, value, quantity)
    )

def get_items_by_box(box_id):
    return call_procedure("get_items_by_box", (box_id,))
