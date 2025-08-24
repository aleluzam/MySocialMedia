from flask import Flask, jsonify, Blueprint
from database import db
from config import Config
from models.user_models import UserTable
from models.posts_models import PostTable
from routes.users import users_bp
from routes.posts import posts_bp
from routes.auth import auth_bp


main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def hello():
    return jsonify ({"message": "Welcome to My Social Media"})


def start_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    app.register_blueprint(main_bp)
    app.register_blueprint(users_bp)
    app.register_blueprint(posts_bp)
    app.register_blueprint(auth_bp)
    return app

def create_db(app):
    with app.app_context():
        db.create_all()


if __name__ == '__main__':
    app = start_app()
    create_db(app)
    app.run(debug=True, host="0.0.0.0", port=6000)
