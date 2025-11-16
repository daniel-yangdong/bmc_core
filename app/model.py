from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()


class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    @staticmethod
    def create_default_user():
        """创建默认的root用户"""
        from werkzeug.security import generate_password_hash

        default_user = User.query.filter_by(username='root').first()
        if not default_user:
            user = User(
                username='root',
                password_hash=generate_password_hash('calvin')
            )
            db.session.add(user)
            db.session.commit()
            print("Default user 'root' created successfully")