from flask import jsonify
from auth.service.class_service import ClassService


class ClassController:

    @staticmethod
    def get_classes_by_trainer(trainer_id):
        data = ClassService.get_classes_by_trainer(trainer_id)
        return jsonify(data), 200

    @staticmethod
    def get_classes_by_client(client_id):
        data = ClassService.get_classes_by_client(client_id)
        return jsonify(data), 200
