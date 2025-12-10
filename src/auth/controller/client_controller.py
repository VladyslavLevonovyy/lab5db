from auth.service.client_service import ClientService

service = ClientService()


class ClientController:

    def get_all(self):
        return service.get_all()

    def get_by_id(self, client_id):
        return service.get_by_id(client_id)

    def create(self, data):
        service.create(data)
        return {"status": "created"}

    def update(self, client_id, data):
        service.update(client_id, data["full_name"])
        return {"status": "updated"}

    def delete(self, client_id):
        service.delete(client_id)
        return {"status": "deleted"}

    def classes(self, client_id):
        return service.get_classes(client_id)
