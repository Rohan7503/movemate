from pymysql.err import IntegrityError
from flask import Blueprint, render_template, request, jsonify, session
from dao.service_provider_dao import (
    get_all_providers,
    get_providers_by_move,
    link_provider_to_move
)

provider_bp = Blueprint("provider_bp", __name__)

@provider_bp.get("/list/<int:move_id>")
def providers_for_move(move_id):
    cid = session.get("customer_id")
    if not cid:
        return render_template("error.html", message="Not logged in"), 401
    try:
        all_providers = get_all_providers()
        linked_providers = get_providers_by_move(move_id)
        return render_template("providers.html", all_providers=all_providers, linked_providers=linked_providers, move_id=move_id)
    except Exception as e:
        return render_template("error.html", message=str(e)), 500

@provider_bp.post("/link")
def link():
    cid = session.get("customer_id")
    if not cid:
        return render_template("error.html", message="Not logged in"), 401

    data = request.form
    try:
        link_provider_to_move(
            move_id=data.get("move_id"),
            provider_id=data.get("provider_id")
        )
        return render_template("providers.html",
                               message="Provider linked successfully",
                               all_providers=get_all_providers(),
                               linked_providers=get_providers_by_move(data.get("move_id")),
                               move_id=data.get("move_id"))
    except IntegrityError as err:
        if err.args[0] == 1062:
            return render_template(
                "providers.html",
                error="This provider is already linked to this move.",
                all_providers=get_all_providers(),
                linked_providers=get_providers_by_move(data.get("move_id")),
                move_id=data.get("move_id")
            ), 409
        else:
            return render_template("error.html", message=str(err)), 500
    except Exception as e:
        return render_template("error.html", message=str(e)), 500
