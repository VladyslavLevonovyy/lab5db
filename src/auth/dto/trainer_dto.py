class TrainerDTO:
    def to_dict(self, t):
        return {
            "id": t.trainer_id,
            "full_name": t.full_name,
            "specialty": t.specialty
        }
