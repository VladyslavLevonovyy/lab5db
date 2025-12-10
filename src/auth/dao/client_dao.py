from auth.domain.models import Client
from database import db


class ClientDAO:
    @staticmethod
    def get_all():
        return Client.query.order_by(Client.client_id).all()

    @staticmethod
    def get_by_id(client_id: int):
        return Client.query.get(client_id)

    @staticmethod
    def create(data: dict):
        new_client = Client(
            full_name=data.get("full_name"),
            phone=data.get("phone"),
            email=data.get("email"),
            reg_date=data.get("reg_date"),
        )
        db.session.add(new_client)
        db.session.commit()
        return new_client

    @staticmethod
    def update(client_id: int, data: dict):
        client = Client.query.get(client_id)
        if not client:
            return None

        for field in ["full_name", "phone", "email", "reg_date"]:
            if field in data:
                setattr(client, field, data[field])

        db.session.commit()
        return client

    @staticmethod
    def delete(client_id: int):
        client = Client.query.get(client_id)
        if not client:
            return False

        db.session.delete(client)
        db.session.commit()
        return True
