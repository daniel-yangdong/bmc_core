from flask import Blueprint, request, jsonify
import jwt
import datetime
from app.model import db, User
from app.config import Config

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        token = data.get('token')
        if token:
            try:
                payload = jwt.decode(token, Config.SECRET_KEY, algorithms=['HS256'])
                # Token 有效，直接返回
                return jsonify({
                    'success': True,
                    'message': 'Token 有效',
                    'token': token,
                    'user_id': payload['user_id'],
                    'username': payload['username']
                }), 200
            except (jwt.ExpiredSignatureError, jwt.InvalidTokenError):
                # Token 无效，继续用户名密码验证
                pass

        if not data or not data.get('username') or not data.get('password'):
            return jsonify({
                'success': False,
                'message': '用户名和密码是必需的'
            }), 400

        username = data.get('username')
        password = data.get('password')

        user = User.query.filter_by(username=username).first()

        if user and user.check_password(password):
            token = jwt.encode({
                'user_id': user.id,
                'username': user.username,
                'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=3)
            }, Config.SECRET_KEY, algorithm='HS256')

            return jsonify({
                'success': True,
                'token': token
            }), 200
        else:
            return jsonify({
                'success': False,
                'message': '用户名或密码错误'
            }), 401

    except Exception as e:
        return jsonify({
            'success': False,
            'message': '服务器内部错误'
        }), 500


@auth_bp.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy'})