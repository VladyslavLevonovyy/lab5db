from auth.dao.client_dao import ClientDAO


class ClientService:
    @staticmethod
    def get_all():
        return ClientDAO.get_all()

    @staticmethod
    def get_by_id(client_id: int):
        return ClientDAO.get_by_id(client_id)

    @staticmethod
    def create(data: dict):
        return ClientDAO.create(data)

    @staticmethod
    def update(client_id: int, data: dict):
        return ClientDAO.update(client_id, data)

    @staticmethod
    def delete(client_id: int):
        return ClientDAO.delete(client_id)

    @staticmethod
    def get_client_classes(client_id: int):
        client = ClientDAO.get_by_id(client_id)
        if not client:
            return []
        # client.classes — це список ClientClasses; беремо звідти class_obj
        return [link.class_obj for link in client.classes]
