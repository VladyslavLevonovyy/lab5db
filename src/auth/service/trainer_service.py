from auth.dao.trainer_dao import TrainerDAO


class TrainerService:
    @staticmethod
    def get_all():
        return TrainerDAO.get_all()

    @staticmethod
    def get_classes(trainer_id: int):
        # тут використовуємо сирий SQL із DAO, щоб показати роботу DAO
        return TrainerDAO.get_classes(trainer_id)
