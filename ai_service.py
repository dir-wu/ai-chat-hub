import asyncio
import aiohttp
import json
import os
from typing import Dict, Optional
from openai import OpenAI

class AIService:
    def __init__(self):
        self.openai_client = None
        
    def setup_openai(self, api_key: str):
        """設置 OpenAI 客戶端"""
        try:
            self.openai_client = OpenAI(api_key=api_key)
            return True
        except Exception as e:
            print(f"OpenAI 設置失敗: {e}")
            return False
    
    async def call_chatgpt(self, question: str, api_key: str) -> str:
        """呼叫 ChatGPT API"""
        try:
            if not self.openai_client or self.openai_client.api_key != api_key:
                self.setup_openai(api_key)
            
            response = self.openai_client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "user", "content": question}
                ],
                max_tokens=500,
                temperature=0.7
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            return f"ChatGPT API 錯誤: {str(e)}"
    
    async def call_gemini(self, question: str, api_key: str) -> str:
        """呼叫 Google Gemini API"""
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={api_key}"
            
            payload = {
                "contents": [{
                    "parts": [{
                        "text": question
                    }]
                }]
            }
            
            async with aiohttp.ClientSession() as session:
                async with session.post(url, json=payload) as response:
                    if response.status == 200:
                        data = await response.json()
                        if 'candidates' in data and len(data['candidates']) > 0:
                            content = data['candidates'][0]['content']['parts'][0]['text']
                            return content.strip()
                        else:
                            return "Gemini API 未返回有效回應"
                    else:
                        error_text = await response.text()
                        return f"Gemini API 錯誤 ({response.status}): {error_text}"
                        
        except Exception as e:
            return f"Gemini API 錯誤: {str(e)}"
    
    async def call_perplexity(self, question: str, api_key: str) -> str:
        """呼叫 Perplexity API"""
        try:
            url = "https://api.perplexity.ai/chat/completions"
            
            headers = {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "model": "llama-3.1-sonar-small-128k-online",
                "messages": [
                    {"role": "user", "content": question}
                ],
                "max_tokens": 500,
                "temperature": 0.7
            }
            
            async with aiohttp.ClientSession() as session:
                async with session.post(url, headers=headers, json=payload) as response:
                    if response.status == 200:
                        data = await response.json()
                        if 'choices' in data and len(data['choices']) > 0:
                            content = data['choices'][0]['message']['content']
                            return content.strip()
                        else:
                            return "Perplexity API 未返回有效回應"
                    else:
                        error_text = await response.text()
                        return f"Perplexity API 錯誤 ({response.status}): {error_text}"
                        
        except Exception as e:
            return f"Perplexity API 錯誤: {str(e)}"
    
    async def call_grok(self, question: str, api_key: str) -> str:
        """呼叫 Grok API (xAI)"""
        try:
            url = "https://api.x.ai/v1/chat/completions"
            
            headers = {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "messages": [
                    {"role": "user", "content": question}
                ],
                "model": "grok-beta",
                "stream": False,
                "temperature": 0.7
            }
            
            async with aiohttp.ClientSession() as session:
                async with session.post(url, headers=headers, json=payload) as response:
                    if response.status == 200:
                        data = await response.json()
                        if 'choices' in data and len(data['choices']) > 0:
                            content = data['choices'][0]['message']['content']
                            return content.strip()
                        else:
                            return "Grok API 未返回有效回應"
                    else:
                        error_text = await response.text()
                        return f"Grok API 錯誤 ({response.status}): {error_text}"
                        
        except Exception as e:
            return f"Grok API 錯誤: {str(e)}"
    
    async def get_all_responses(self, question: str, configs: Dict) -> Dict[str, str]:
        """同時呼叫所有配置的 AI 平台"""
        tasks = []
        platform_tasks = {}
        
        # 為每個配置的平台創建異步任務
        for platform_name, config in configs.items():
            api_key = config.get('api_key')
            if not api_key:
                continue
                
            if platform_name.lower() == 'chatgpt':
                task = self.call_chatgpt(question, api_key)
            elif platform_name.lower() == 'gemini':
                task = self.call_gemini(question, api_key)
            elif platform_name.lower() == 'perplexity':
                task = self.call_perplexity(question, api_key)
            elif platform_name.lower() == 'grok':
                task = self.call_grok(question, api_key)
            else:
                continue
            
            platform_tasks[platform_name.lower()] = task
        
        # 同時執行所有任務
        if platform_tasks:
            results = await asyncio.gather(*platform_tasks.values(), return_exceptions=True)
            
            # 組合結果
            responses = {}
            for i, (platform, task) in enumerate(platform_tasks.items()):
                result = results[i]
                if isinstance(result, Exception):
                    responses[platform] = f"{platform.title()} API 錯誤: {str(result)}"
                else:
                    responses[platform] = result
            
            return responses
        
        return {}

# 全域 AI 服務實例
ai_service = AIService()

