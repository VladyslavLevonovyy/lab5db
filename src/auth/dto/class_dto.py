class ClassDTO:
    def to_dict(self, cl):
        return {
            "class_id": cl.class_id,
            "trainer_id": cl.trainer_id,
            "service_id": cl.service_id,
            "scheduled_at": str(cl.scheduled_at)
        }
