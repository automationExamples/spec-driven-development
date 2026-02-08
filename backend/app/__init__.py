from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager

db = SQLAlchemy()
jwt = JWTManager()


def create_app(config_class=None):
    app = Flask(__name__)

    if config_class:
        app.config.from_object(config_class)
    else:
        from app.config import Config
        app.config.from_object(Config)

    CORS(app, resources={r"/api/*": {"origins": "*"}})
    db.init_app(app)
    jwt.init_app(app)

    from app.auth import auth_bp
    from app.stock import stock_bp

    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(stock_bp, url_prefix="/api/stock")

    with app.app_context():
        db.create_all()

    return app
