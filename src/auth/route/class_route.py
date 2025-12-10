from flask import Blueprint, jsonify
from auth.service.class_service import ClassService

class_bp = Blueprint("classes", __name__)


# просто вивід всієї таблиці class_schedule
@class_bp.route("/", methods=["GET"])
def get_all_classes():
    rows = ClassService.get_all()  # list[dict]
    return jsonify(rows), 200


# M:M з іншого боку — для заняття вивести всіх клієнтів
@class_bp.route("/<int:class_id>/clients", methods=["GET"])
def get_class_clients(class_id):
    clients = ClassService.get_clients(class_id)
    return jsonify(clients), 200
