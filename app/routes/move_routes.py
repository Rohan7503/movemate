from datetime import date
from flask import Blueprint, jsonify, request, session, render_template
from dao.move_dao import create_move, get_moves_by_customer, update_move, delete_move
from dao.address_dao import create_or_get_address

move_bp = Blueprint("move_bp", __name__)

@move_bp.get("/list")
def list_moves():
    cid = session.get("customer_id")
    if not cid:
        return render_template("error.html", message="Not logged in"), 401
    try:
        moves = get_moves_by_customer(cid)
        if not moves:
            return render_template("moves.html", moves=[], message="No moves found")
        return render_template("moves.html", moves=moves)
    except Exception as e:
        return render_template("error.html", message=str(e)), 500

@move_bp.post("/create")
def create():
    cid = session.get("customer_id")
    if not cid:
        return render_template("error.html", message="Not logged in"), 401

    data = request.form
    try:
        source_address_id = create_or_get_address(
            st_no=data.get('source_st_no'),
            st_name=data.get('source_st_name'),
            town=data.get('source_town'),
            zip=data.get('source_zip')
        )
        dest_address_id = create_or_get_address(
            st_no=data.get('dest_st_no'),
            st_name=data.get('dest_st_name'),
            town=data.get('dest_town'),
            zip=data.get('dest_zip')
        )
        move_id = create_move(
            customer_id=cid,
            source_address_id=source_address_id[0].get('address_id'),
            dest_address_id=dest_address_id[0].get('address_id'),
            move_date=date.fromisoformat(data.get('move_date')),
            est_cost=data.get('est_cost'),
            status=data.get('status', 'planned')
        )
        # After creation, show the updated list
        moves = get_moves_by_customer(cid)
        return render_template("moves.html", moves=moves, message="Move created successfully")
    except Exception as e:
        return render_template("error.html", message=str(e)), 500

@move_bp.post("/update/<int:move_id>")
def update(move_id):
    cid = session.get("customer_id")
    if not cid:
        return render_template("error.html", message="Not logged in"), 401

    data = request.form
    try:
        update_move(
            move_id=move_id,
            est_cost=data.get('est_cost'),
            status=data.get('status')
        )
        moves = get_moves_by_customer(cid)
        return render_template("moves.html", moves=moves, message="Move updated successfully")
    except Exception as e:
        return render_template("error.html", message=str(e)), 500

@move_bp.post("/delete/<int:move_id>")
def delete(move_id):
    cid = session.get("customer_id")
    if not cid:
        return render_template("error.html", message="Not logged in"), 401

    try:
        delete_move(move_id)
        moves = get_moves_by_customer(cid)
        return jsonify({"message": "Move deleted successfully", "moves": moves})
    except Exception as e:
        return render_template("error.html", message=str(e)), 500
