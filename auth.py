from flask import Blueprint, request, jsonify, session
from src.models.user import db, User
from werkzeug.security import check_password_hash

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    try:
        data = request.get_json()
        
        if not data or not data.get('username') or not data.get('password'):
            return jsonify({'error': '使用者名稱和密碼為必填項'}), 400
        
        username = data['username'].strip()
        password = data['password']
        
        if len(username) < 3:
            return jsonify({'error': '使用者名稱至少需要3個字符'}), 400
        
        if len(password) < 6:
            return jsonify({'error': '密碼至少需要6個字符'}), 400
        
        # 檢查使用者是否已存在
        existing_user = User.query.filter_by(username=username).first()
        if existing_user:
            return jsonify({'error': '使用者名稱已存在'}), 409
        
        # 創建新使用者
        user = User(username=username)
        user.set_password(password)
        
        db.session.add(user)
        db.session.commit()
        
        # 設置 session
        session['user_id'] = user.id
        session['username'] = user.username
        
        return jsonify({
            'message': '註冊成功',
            'user': user.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'註冊失敗: {str(e)}'}), 500

@auth_bp.route('/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        
        if not data or not data.get('username') or not data.get('password'):
            return jsonify({'error': '使用者名稱和密碼為必填項'}), 400
        
        username = data['username'].strip()
        password = data['password']
        
        # 查找使用者
        user = User.query.filter_by(username=username).first()
        
        if not user or not user.check_password(password):
            return jsonify({'error': '使用者名稱或密碼錯誤'}), 401
        
        # 設置 session
        session['user_id'] = user.id
        session['username'] = user.username
        
        return jsonify({
            'message': '登入成功',
            'user': user.to_dict()
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'登入失敗: {str(e)}'}), 500

@auth_bp.route('/logout', methods=['POST'])
def logout():
    session.clear()
    return jsonify({'message': '登出成功'}), 200

@auth_bp.route('/me', methods=['GET'])
def get_current_user():
    if 'user_id' not in session:
        return jsonify({'error': '未登入'}), 401
    
    user = User.query.get(session['user_id'])
    if not user:
        session.clear()
        return jsonify({'error': '使用者不存在'}), 401
    
    return jsonify({'user': user.to_dict()}), 200

