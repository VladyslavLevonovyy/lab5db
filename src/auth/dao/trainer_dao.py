from sqlalchemy import text
from database import db
from auth.domain.models import Trainer


class TrainerDAO:
    @staticmethod
    def get_all():
        return Trainer.query.order_by(Trainer.trainer_id).all()

    @staticmethod
    def get_by_id(trainer_id: int):
        return Trainer.query.get(trainer_id)

    @staticmethod
    def get_classes(trainer_id: int):
        sql = text(
            """
            SELECT class_id, service_id, trainer_id, scheduled_at, max_clients
            FROM class_schedule
            WHERE trainer_id = :trainer_id
        """
        )
        result = db.session.execute(sql, {"trainer_id": trainer_id})
        return [dict(row._mapping) for row in result]
