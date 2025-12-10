from flask import Blueprint, jsonify, request
from sqlalchemy.exc import IntegrityError
from auth.service.client_service import ClientService
from database import db

client_bp = Blueprint("clients", __name__)


def client_to_dict(c):
    return {
        "client_id": c.client_id,
        "full_name": c.full_name,
        "email": c.email,
        "phone": c.phone,
        "reg_date": c.reg_date,
    }


@client_bp.route("/", methods=["GET"])
def get_all_clients():
    clients = ClientService.get_all()
    return jsonify([client_to_dict(c) for c in clients]), 200


@client_bp.route("/<int:client_id>", methods=["GET"])
def get_client_by_id(client_id):
    c = ClientService.get_by_id(client_id)
    if not c:
        return jsonify({"error": "Client not found"}), 404
    return jsonify(client_to_dict(c)), 200


@client_bp.route("/", methods=["POST"])
def create_client():
    data = request.get_json() or {}
    try:
        new_client = ClientService.create(data)
        return (
            jsonify(
                {
                    "message": "created",
                    "client": client_to_dict(new_client),
                }
            ),
            201,
        )
    except IntegrityError:
        db.session.rollback()
        return (
            jsonify(
                {
                    "error": "Integrity error",
                    "details": "Email must be unique",
                }
            ),
            400,
        )


@client_bp.route("/<int:client_id>", methods=["PUT"])
def update_client(client_id):
    data = request.get_json() or {}
    updated = ClientService.update(client_id, data)
    if not updated:
        return jsonify({"error": "Client not found"}), 404

    return (
        jsonify(
            {
                "message": "updated",
                "client": client_to_dict(updated),
            }
        ),
        200,
    )


@client_bp.route("/<int:client_id>", methods=["DELETE"])
def delete_client(client_id):
    ok = ClientService.delete(client_id)
    if not ok:
        return jsonify({"error": "Client not found"}), 404

    return jsonify({"message": "deleted", "client_id": client_id}), 200


# M:M — для клієнта вивести всі заняття, куди він записаний
@client_bp.route("/<int:client_id>/classes", methods=["GET"])
def get_client_classes(client_id):
    classes = ClientService.get_client_classes(client_id)
    return (
        jsonify(
            [
                {
                    "class_id": c.class_id,
                    "service_id": c.service_id,
                    "trainer_id": c.trainer_id,
                    "scheduled_at": c.scheduled_at.strftime("%Y-%m-%d %H:%M:%S"),
                    "max_clients": c.max_clients,
                }
                for c in classes
            ]
        ),
        200,
    )
