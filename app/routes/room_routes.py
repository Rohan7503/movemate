from flask import Blueprint, request, session, render_template
from dao.room_dao import create_room, get_rooms_by_move

room_bp = Blueprint("room_bp", __name__)

@room_bp.get("/list/<int:move_id>")
def list_rooms(move_id):
    cid = session.get("customer_id")
    if not cid:
        return render_template("error.html", message="Not logged in"), 401
    try:
        rooms = get_rooms_by_move(move_id)
        if not rooms:
            return render_template("rooms.html", rooms=[], move_id=move_id, message="No rooms available for this move.")
        return render_template("rooms.html", rooms=rooms, move_id=move_id)
    except Exception as e:
        return render_template("error.html", message=str(e)), 500

@room_bp.post("/create")
def create():
    data = request.form
    try:
        room_id = create_room(
            move_id=data.get("move_id"),
            room_name=data.get("room_name"),
        )
        rooms = get_rooms_by_move(data.get("move_id"))
        return render_template("rooms.html", rooms=rooms, move_id=data.get("move_id"), message="Room created successfully")
    except Exception as e:
        return render_template("error.html", message=str(e)), 500
