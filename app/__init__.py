import os
from flask import Flask
from app.config import config_by_name
from app.extensions import db, migrate, jwt, cors


def create_app(config_name=None):
    """Application factory: builds and configures the Flask app."""
    config_name = config_name or os.environ.get("FLASK_ENV", "development")

    app = Flask(__name__, static_folder="static", static_url_path="")
    app.config.from_object(config_by_name[config_name])

    _init_extensions(app)
    _register_blueprints(app)
    _register_frontend_route(app)

    return app


def _init_extensions(app):
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    cors.init_app(app, resources={r"/api/*": {"origins": "*"}})

    with app.app_context():
        from app import models  # noqa: F401  (registers models for migrations)


def _register_blueprints(app):
    from app.routes.auth import auth_bp
    app.register_blueprint(auth_bp)


def _register_frontend_route(app):
    """Serve your existing static index.html at the root URL."""
    @app.route("/")
    def index():
        return app.send_static_file("index.html")

def _register_blueprints(app):
    from app.routes.auth import auth_bp
    from app.routes.products import products_bp
    from app.routes.contact import contact_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(products_bp)
    app.register_blueprint(contact_bp)