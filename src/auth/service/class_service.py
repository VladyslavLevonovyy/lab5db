from auth.dao.class_dao import ClassDAO


class ClassService:
    @staticmethod
    def get_all():
        return ClassDAO.get_all()

    @staticmethod
    def get_clients(class_id: int):
        return ClassDAO.get_class_clients(class_id)
