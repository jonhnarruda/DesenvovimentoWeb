from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

db = SQLAlchemy()

login_manager = LoginManager()

def create_app():
    app = Flask(__name__)
    app.config.from_object("App.config.Config")

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"
    login_manager.login_message = "Faça login para acessar esta página."

    # Importa Blueprints
    from App.routes.rotas import rotas
    from App.auth import auth

    app.register_blueprint(rotas)
    app.register_blueprint(auth)

    return app


