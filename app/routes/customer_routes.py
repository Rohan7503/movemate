from flask import Blueprint, request, session, render_template
from dao.customer_dao import create_customer, get_customer_by_id, update_customer
from dao.login_dao import create_login

customer_bp = Blueprint("customer_bp", __name__)

@customer_bp.get("/register")
def register_page():
    return render_template("register.html")

@customer_bp.post("/register")
def register():
    data = request.form
    try:
        result = create_customer(
            name=data.get('name'),
            email=data.get('email'),
            phone=data.get('phone'),
            st_no=data.get('st_no'),
            st_name=data.get('st_name'),
            town=data.get('town'),
            zip=data.get('zip')
        )
        customer_id = result[0]["customer_id"]

        create_login(
            username=data.get('username'),
            password=data.get('password'),
            customer_id=customer_id
        )

        return render_template("login.html", message="Registration successful")

    except Exception as e:
        return render_template("register.html", error=str(e)), 500


@customer_bp.get("/profile")
def profile():
    cid = session.get("customer_id")
    if not cid:
        return render_template("error.html", message="Not logged in"), 401
    try:
        customer = get_customer_by_id(cid)
        if not customer:
            return render_template("error.html", message="Customer not found"), 404
        customer = customer[0]
        return render_template("profile.html", customer=customer)
    except Exception as e:
        return render_template("error.html", message=str(e)), 500


@customer_bp.post("/profile/update")
def update_profile():
    cid = session.get("customer_id")
    if not cid:
        return render_template("error.html", message="Not logged in"), 401

    data = request.form
    try:
        update_customer(
            customer_id=cid,
            phone=data.get('phone'),
            st_no=data.get('st_no'),
            st_name=data.get('st_name'),
            town=data.get('town'),
            zip=data.get('zip')
        )
        # After update, fetch updated profile
        customer = get_customer_by_id(cid)[0]
        return render_template("profile.html", customer=customer, message="Profile updated successfully")
    except Exception as e:
        return render_template("error.html", message=str(e)), 500