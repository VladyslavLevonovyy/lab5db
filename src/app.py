from flask import Flask
from database import db
from auth.route.client_route import client_bp
from auth.route.trainer_route import trainer_bp
from auth.route.class_route import class_bp
from auth.route.stored_route import stored_bp   # ← ДОДАНО


def create_app():
    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:root1234!@localhost:3306/gym_lab1"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    app.register_blueprint(client_bp, url_prefix="/clients")
    app.register_blueprint(trainer_bp, url_prefix="/trainers")
    app.register_blueprint(class_bp, url_prefix="/classes")
    app.register_blueprint(stored_bp, url_prefix="/stored")  # ← ДОДАНО

    return app
