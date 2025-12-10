class ClientModel:

    @staticmethod
    def get_all():
        return []

    @staticmethod
    def get_by_id(client_id):
        return {"id": client_id}

    @staticmethod
    def create(data):
        return data

    @staticmethod
    def update(client_id, data):
        return {"id": client_id, **data}

    @staticmethod
    def delete(client_id):
        return {"message": f"Client {client_id} deleted"}
