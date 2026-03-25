from flask import Blueprint, request, session, render_template
from dao.customer_dao import get_customer_by_id
from dao.login_dao import validate_login

auth_bp = Blueprint("auth_bp", __name__)

@auth_bp.get("/login")
def login_page():
    return render_template("login.html")

@auth_bp.post("/login")
def login():
    data = request.form
    try:
        login = validate_login(data.get("username"))
    except Exception as e:
        return render_template("login.html", error=str(e)), 500

    if not login:
        return render_template("login.html", error="Invalid username"), 401

    login = login[0]
    if login and login["password"] == data["password"]:
        session["customer_id"] = login["customer_id"]
        try:
            customer = get_customer_by_id(session["customer_id"])
            if not customer:
                return render_template("error.html", message="Customer not found"), 404
            customer = customer[0]
            return render_template("profile.html", customer=customer)
        except Exception as e:
            return render_template("error.html", message=str(e)), 500

    return render_template("login.html", error="Invalid password"), 401
