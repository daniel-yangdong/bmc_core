from flask import Flask
from app.config import Config
from app.model import db, User


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # 初始化数据库
    db.init_app(app)

    # 注册蓝图
    from app.routes import auth_bp
    app.register_blueprint(auth_bp)

    with app.app_context():
        db.create_all()
        User.create_default_user()

    return app