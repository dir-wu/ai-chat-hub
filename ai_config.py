from flask import Blueprint, request, jsonify, session
from src.models.user import db, AiPlatformConfig

ai_config_bp = Blueprint('ai_config', __name__)

def require_auth():
    if 'user_id' not in session:
        return jsonify({'error': '請先登入'}), 401
    return None

@ai_config_bp.route('/ai_configs', methods=['GET'])
def get_ai_configs():
    auth_error = require_auth()
    if auth_error:
        return auth_error
    
    try:
        user_id = session['user_id']
        configs = AiPlatformConfig.query.filter_by(user_id=user_id).all()
        
        return jsonify({
            'configs': [config.to_dict() for config in configs]
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'獲取設定失敗: {str(e)}'}), 500

@ai_config_bp.route('/ai_configs', methods=['POST'])
def create_ai_config():
    auth_error = require_auth()
    if auth_error:
        return auth_error
    
    try:
        data = request.get_json()
        
        if not data or not data.get('platform_name'):
            return jsonify({'error': '平台名稱為必填項'}), 400
        
        user_id = session['user_id']
        platform_name = data['platform_name'].strip()
        
        # 檢查是否已存在該平台的設定
        existing_config = AiPlatformConfig.query.filter_by(
            user_id=user_id, 
            platform_name=platform_name
        ).first()
        
        if existing_config:
            return jsonify({'error': f'{platform_name} 平台設定已存在'}), 409
        
        # 創建新設定
        config = AiPlatformConfig(
            user_id=user_id,
            platform_name=platform_name,
            api_key=data.get('api_key', ''),
            username=data.get('username', ''),
            password=data.get('password', '')
        )
        
        db.session.add(config)
        db.session.commit()
        
        return jsonify({
            'message': '設定創建成功',
            'config': config.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'創建設定失敗: {str(e)}'}), 500

@ai_config_bp.route('/ai_configs/<int:config_id>', methods=['PUT'])
def update_ai_config(config_id):
    auth_error = require_auth()
    if auth_error:
        return auth_error
    
    try:
        user_id = session['user_id']
        config = AiPlatformConfig.query.filter_by(id=config_id, user_id=user_id).first()
        
        if not config:
            return jsonify({'error': '設定不存在'}), 404
        
        data = request.get_json()
        if not data:
            return jsonify({'error': '無效的請求數據'}), 400
        
        # 更新設定
        if 'api_key' in data:
            config.api_key = data['api_key']
        if 'username' in data:
            config.username = data['username']
        if 'password' in data:
            config.password = data['password']
        
        db.session.commit()
        
        return jsonify({
            'message': '設定更新成功',
            'config': config.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'更新設定失敗: {str(e)}'}), 500

@ai_config_bp.route('/ai_configs/<int:config_id>', methods=['DELETE'])
def delete_ai_config(config_id):
    auth_error = require_auth()
    if auth_error:
        return auth_error
    
    try:
        user_id = session['user_id']
        config = AiPlatformConfig.query.filter_by(id=config_id, user_id=user_id).first()
        
        if not config:
            return jsonify({'error': '設定不存在'}), 404
        
        db.session.delete(config)
        db.session.commit()
        
        return jsonify({'message': '設定刪除成功'}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'刪除設定失敗: {str(e)}'}), 500

