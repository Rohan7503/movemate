from db import call_procedure

def create_box(room_id, label, weight, fragile):
    return call_procedure("create_box", (room_id, label, weight, fragile))

def get_boxes_by_room(room_id):
    return call_procedure("get_boxes_by_room", (room_id,))