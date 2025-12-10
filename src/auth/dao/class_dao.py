from sqlalchemy import text
from database import db


class ClassDAO:
    @staticmethod
    def get_all():
        sql = text(
            """
            SELECT class_id, service_id, trainer_id, scheduled_at, max_clients
            FROM class_schedule
            ORDER BY class_id
        """
        )
        result = db.session.execute(sql)
        return [dict(row._mapping) for row in result]

    @staticmethod
    def get_class_clients(class_id: int):
        sql = text(
            """
            SELECT c.client_id, c.full_name, c.email, c.phone, c.reg_date
            FROM clients c
            JOIN client_classes cc ON c.client_id = cc.client_id
            WHERE cc.class_id = :class_id
        """
        )
        result = db.session.execute(sql, {"class_id": class_id})
        return [dict(row._mapping) for row in result]
