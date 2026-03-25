from flask import Blueprint, request, session, render_template
from dao.item_dao import create_item, get_items_by_box

item_bp = Blueprint("item_bp", __name__)

@item_bp.get("/list/<int:box_id>")
def list_items(box_id):
    cid = session.get("customer_id")
    if not cid:
        return render_template("error.html", message="Not logged in"), 401
    try:
        items = get_items_by_box(box_id)
        if not items:
            return render_template("items.html", items=[], box_id=box_id, message="No items found in this box")
        return render_template("items.html", items=items, box_id=box_id)
    except Exception as e:
        return render_template("error.html", message=str(e)), 500

@item_bp.post("/create")
def create():
    cid = session.get("customer_id")
    if not cid:
        return render_template("error.html", message="Not logged in"), 401

    data = request.form
    try:
        item_id = create_item(
            box_id=data.get("box_id"),
            item_name=data.get("item_name"),
            category=data.get("category"),
            value=data.get("value"),
            quantity=data.get("quantity", 1)
        )
        items = get_items_by_box(data.get("box_id"))
        return render_template("items.html", items=items, box_id=data.get("box_id"), message="Item created successfully")
    except Exception as e:
        return render_template("error.html", message=str(e)), 500
