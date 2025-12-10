from flask import Blueprint, request, jsonify
from database import db
from sqlalchemy import text

stored_bp = Blueprint("stored", __name__)

# 2a — call add_client()


@stored_bp.route("/add-client", methods=["POST"])
def add_client():
    data = request.json
    sql = text("CALL add_client(:name, :phone, :email, :date)")
    db.session.execute(sql, {
        "name": data["full_name"],
        "phone": data["phone"],
        "email": data["email"],
        "date": data["reg_date"]
    })
    db.session.commit()
    return jsonify({"status": "client added"})


# 2b — call add_client_to_class()
@stored_bp.route("/add-to-class", methods=["POST"])
def add_to_class():
    data = request.json
    sql = text("CALL add_client_to_class(:email, :class_id)")
    db.session.execute(sql, {
        "email": data["email"],
        "class_id": data["class_id"]
    })
    db.session.commit()
    return jsonify({"status": "added to class"})


# 2c — call insert_nonames()
@stored_bp.route("/nonames", methods=["POST"])
def nonames():
    db.session.execute(text("CALL insert_nonames()"))
    db.session.commit()
    return jsonify({"status": "10 nonames inserted"})


# 2d — call show_max_price()
@stored_bp.route("/max-price", methods=["GET"])
def max_price():
    result = db.session.execute(text("CALL show_max_price()"))
    max_price = result.fetchone()[0]
    return jsonify({"max_price": max_price})


# 2e — call random_split_clients()
@stored_bp.route("/random-split", methods=["POST"])
def random_split():
    db.session.execute(text("CALL random_split_clients()"))
    db.session.commit()
    return jsonify({"status": "random split done"})
