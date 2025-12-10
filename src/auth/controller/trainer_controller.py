from auth.service.trainer_service import TrainerService
from auth.dto.trainer_dto import TrainerDTO


class TrainerController:
    def get_all(self):
        trainers = TrainerService().get_trainers()
        return [TrainerDTO().to_dict(t) for t in trainers]
