from flask import Flask, redirect, url_for

from .blueprints.main import bp as main_bp
from .config import Config
from .extensions.bcrypt import bcrypt
from .extensions.db import db
from .functions import __import_all__


def create_app(config_class: type[Config] | None = None) -> Flask:
    app = Flask(__name__, instance_relative_config=False)

    app.config.from_object(config_class or Config())

    @app.context_processor
    def _():
        return {"Config": Config}

    db.init_app(app)
    bcrypt.init_app(app)

    with app.app_context():
        __import_all__("app.models")

        db.create_all()

    app.register_blueprint(main_bp)

    @app.errorhandler(404)
    def _(_):
        return redirect(url_for("main.main"))

    return app
