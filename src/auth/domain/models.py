from database import db


class Client(db.Model):
    __tablename__ = "clients"

    client_id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(150), nullable=False)
    phone = db.Column(db.String(50))
    email = db.Column(db.String(150), unique=True)
    reg_date = db.Column(db.Date, nullable=False)

    # зв’язки
    programs = db.relationship(
        "ClientProgram", back_populates="client", lazy="select")
    classes = db.relationship(
        "ClientClasses", back_populates="client", lazy="select")


class Trainer(db.Model):
    __tablename__ = "trainers"

    trainer_id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(150), nullable=False)
    specialty = db.Column(db.String(150))
    phone = db.Column(db.String(50))
    hire_date = db.Column(db.Date)

    classes = db.relationship(
        "ClassSchedule", back_populates="trainer", lazy="select")


class ClassSchedule(db.Model):
    __tablename__ = "class_schedule"

    class_id = db.Column(db.Integer, primary_key=True)
    service_id = db.Column(db.Integer, nullable=False)
    trainer_id = db.Column(db.Integer, db.ForeignKey("trainers.trainer_id"))
    scheduled_at = db.Column(db.DateTime, nullable=False)
    max_clients = db.Column(db.Integer)

    trainer = db.relationship(
        "Trainer", back_populates="classes", lazy="joined")
    clients = db.relationship(
        "ClientClasses", back_populates="class_obj", lazy="select")


class ClientClasses(db.Model):
    __tablename__ = "client_classes"

    client_id = db.Column(
        db.Integer, db.ForeignKey("clients.client_id"), primary_key=True
    )
    class_id = db.Column(
        db.Integer, db.ForeignKey("class_schedule.class_id"), primary_key=True
    )
    sign_up_date = db.Column(db.DateTime)

    client = db.relationship("Client", back_populates="classes", lazy="joined")
    class_obj = db.relationship(
        "ClassSchedule", back_populates="clients", lazy="joined")


# нижче — просто щоб SQLAlchemy не психував, якщо хтось захоче ці таблиці
class TrainingProgram(db.Model):
    __tablename__ = "training_programs"

    program_id = db.Column(db.Integer, primary_key=True)
    program_name = db.Column(db.String(150), nullable=False)
    difficulty = db.Column(
        db.Enum("Beginner", "Intermediate", "Advanced"), nullable=False
    )

    clients = db.relationship(
        "ClientProgram", back_populates="program", lazy="select")


class ClientProgram(db.Model):
    __tablename__ = "client_programs"

    client_program_id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey(
        "clients.client_id"), nullable=False)
    trainer_id = db.Column(db.Integer, db.ForeignKey("trainers.trainer_id"))
    program_id = db.Column(
        db.Integer, db.ForeignKey("training_programs.program_id"), nullable=False
    )
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date)

    client = db.relationship(
        "Client", back_populates="programs", lazy="joined")
    program = db.relationship(
        "TrainingProgram", back_populates="clients", lazy="joined")
