from db import call_procedure

def create_room(move_id, room_name):
    return call_procedure("create_room", (move_id, room_name))

def get_rooms_by_move(move_id):
    return call_procedure("get_rooms_by_move", (move_id,))
