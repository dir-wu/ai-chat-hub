from flask import Blueprint, request, jsonify, session
from src.models.user import db, ConversationHistory, AiPlatformConfig
from src.services.ai_service_simple import simple_ai_service
import asyncio
from datetime import datetime

chat_bp = Blueprint('chat', __name__)

def require_auth():
    if 'user_id' not in session:
        return jsonify({'error': '請先登入'}), 401
    return None

@chat_bp.route('/chat', methods=['POST'])
def chat():
    auth_error = require_auth()
    if auth_error:
        return auth_error
    
    try:
        data = request.get_json()
        
        if not data or not data.get('question'):
            return jsonify({'error': '問題為必填項'}), 400
        
        user_id = session['user_id']
        question = data['question'].strip()
        
        if not question:
            return jsonify({'error': '問題不能為空'}), 400
        
        # 獲取使用者的AI平台設定
        configs = AiPlatformConfig.query.filter_by(user_id=user_id).all()
        config_dict = {config.platform_name.lower(): {
            'api_key': config.api_key,
            'username': config.username,
            'password': config.password
        } for config in configs if config.api_key}
        
        # 定義支援的平台
        platforms = ['gemini', 'perplexity', 'grok', 'chatgpt']
        responses = {}
        
        # 如果有配置的平台，使用真實 AI API
        if config_dict:
            try:
                # 使用 asyncio 同時呼叫所有 AI API
                loop = asyncio.new_event_loop()
                asyncio.set_event_loop(loop)
                ai_responses = loop.run_until_complete(
                    simple_ai_service.get_all_responses(question, config_dict)
                )
                loop.close()
                
                # 合併 AI 回應和預設回應
                for platform in platforms:
                    if platform in ai_responses:
                        responses[platform] = ai_responses[platform]
                    elif platform in config_dict:
                        responses[platform] = f"{platform.title()} API 暫時無法使用，請稍後再試"
                    else:
                        responses[platform] = f"請先在設定中配置 {platform.title()} 的API金鑰"
                        
            except Exception as e:
                # 如果 AI API 呼叫失敗，返回錯誤訊息
                for platform in platforms:
                    if platform in config_dict:
                        responses[platform] = f"{platform.title()} API 呼叫失敗: {str(e)}"
                    else:
                        responses[platform] = f"請先在設定中配置 {platform.title()} 的API金鑰"
        else:
            # 沒有任何配置，返回提示訊息
            for platform in platforms:
                responses[platform] = f"請先在設定中配置 {platform.title()} 的API金鑰或帳號資訊"
        
        # 儲存對話記錄（只儲存有真實回應的平台）
        for platform, response in responses.items():
            if platform in config_dict and not response.startswith("請先在設定中配置"):
                conversation = ConversationHistory(
                    user_id=user_id,
                    platform_name=platform,
                    query=question,
                    response=response
                )
                db.session.add(conversation)
        
        db.session.commit()
        
        return jsonify({
            'question': question,
            'responses': responses,
            'timestamp': datetime.utcnow().isoformat()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'處理對話失敗: {str(e)}'}), 500

@chat_bp.route('/history', methods=['GET'])
def get_history():
    auth_error = require_auth()
    if auth_error:
        return auth_error
    
    try:
        user_id = session['user_id']
        
        # 獲取查詢參數
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 20, type=int)
        platform = request.args.get('platform', '')
        
        # 構建查詢
        query = ConversationHistory.query.filter_by(user_id=user_id)
        
        if platform:
            query = query.filter_by(platform_name=platform.lower())
        
        # 分頁查詢
        conversations = query.order_by(ConversationHistory.timestamp.desc()).paginate(
            page=page, per_page=per_page, error_out=False
        )
        
        return jsonify({
            'conversations': [conv.to_dict() for conv in conversations.items],
            'total': conversations.total,
            'pages': conversations.pages,
            'current_page': page,
            'per_page': per_page
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'獲取歷史記錄失敗: {str(e)}'}), 500

@chat_bp.route('/history/<int:conversation_id>', methods=['DELETE'])
def delete_conversation(conversation_id):
    auth_error = require_auth()
    if auth_error:
        return auth_error
    
    try:
        user_id = session['user_id']
        conversation = ConversationHistory.query.filter_by(
            id=conversation_id, 
            user_id=user_id
        ).first()
        
        if not conversation:
            return jsonify({'error': '對話記錄不存在'}), 404
        
        db.session.delete(conversation)
        db.session.commit()
        
        return jsonify({'message': '對話記錄刪除成功'}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'刪除對話記錄失敗: {str(e)}'}), 500

