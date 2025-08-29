"""
簡化版AI服務，用於部署環境
不包含複雜的依賴，提供基本的模擬回應
"""

class SimpleAIService:
    def __init__(self):
        pass
    
    async def get_all_responses(self, question: str, configs: dict) -> dict:
        """獲取所有平台的模擬回應"""
        responses = {}
        
        for platform_name, config in configs.items():
            api_key = config.get('api_key')
            if api_key:
                # 提供模擬回應，說明需要真實API金鑰
                responses[platform_name] = f"""
{platform_name.title()} 模擬回應：

您的問題：{question}

這是一個演示版本的回應。要獲得真實的AI回答，請：

1. 確保您已配置有效的 {platform_name.title()} API 金鑰
2. API 金鑰需要有足夠的額度
3. 網路連線正常

當前配置狀態：已設定API金鑰（{api_key[:8]}...）

注意：此為演示環境，實際部署時會連接真實的AI服務。
                """.strip()
            else:
                responses[platform_name] = f"請先在設定中配置 {platform_name.title()} 的API金鑰"
        
        return responses

# 全域簡化AI服務實例
simple_ai_service = SimpleAIService()

