class ClientDTO:
    def to_dict(self, c):
        return {
            "id": c.client_id,
            "full_name": c.full_name,
            "phone": c.phone,
            "email": c.email
        }
