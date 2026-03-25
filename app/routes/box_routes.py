from flask import Blueprint, request, session, render_template
from dao.box_dao import create_box, get_boxes_by_room

box_bp = Blueprint("box_bp", __name__)

@box_bp.get("/list/<int:room_id>")
def list_boxes(room_id):
    cid = session.get("customer_id")
    if not cid:
        return render_template("error.html", message="Not logged in"), 401
    try:
        boxes = get_boxes_by_room(room_id)
        if not boxes:
            return render_template("boxes.html", boxes=[], room_id=room_id, message="No boxes found in this room")
        return render_template("boxes.html", boxes=boxes, room_id=room_id)
    except Exception as e:
        return render_template("error.html", message=str(e)), 500

@box_bp.post("/create")
def create():
    cid = session.get("customer_id")
    if not cid:
        return render_template("error.html", message="Not logged in"), 401

    data = request.form
    try:
        box_id = create_box(
            room_id=data.get("room_id"),
            label=data.get("label"),
            weight=data.get("weight"),
            fragile=bool(data.get("fragile"))
        )
        boxes = get_boxes_by_room(data.get("room_id"))
        return render_template("boxes.html", boxes=boxes, room_id=data.get("room_id"), message="Box created successfully")
    except Exception as e:
        return render_template("error.html", message=str(e)), 500
