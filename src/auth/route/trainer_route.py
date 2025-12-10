from flask import Blueprint, jsonify
from auth.domain.models import Trainer

trainer_bp = Blueprint("trainers", __name__)


def trainer_to_dict(t: Trainer):
    return {
        "trainer_id": t.trainer_id,
        "full_name": t.full_name,
        "specialty": t.specialty,
        "phone": t.phone,
        "hire_date": t.hire_date,
    }


@trainer_bp.route("/", methods=["GET"])
def get_all_trainers():
    trainers = Trainer.query.order_by(Trainer.trainer_id).all()
    return jsonify([trainer_to_dict(t) for t in trainers]), 200


# M:1 — для тренера вивести всі його заняття
@trainer_bp.route("/<int:trainer_id>/classes", methods=["GET"])
def trainer_classes(trainer_id):
    t = Trainer.query.get(trainer_id)
    if not t:
        return jsonify({"error": "Trainer not found"}), 404

    return (
        jsonify(
            [
                {
                    "class_id": c.class_id,
                    "service_id": c.service_id,
                    "scheduled_at": c.scheduled_at.strftime("%Y-%m-%d %H:%M:%S"),
                    "max_clients": c.max_clients,
                }
                for c in t.classes
            ]
        ),
        200,
    )
