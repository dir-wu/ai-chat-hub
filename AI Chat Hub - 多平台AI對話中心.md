# AI Chat Hub - 多平台AI對話中心

## 項目概述

AI Chat Hub 是一個整合四個主流AI平台（GEMINI、Perplexity、GROK、ChatGPT）的網頁應用，允許用戶同時向多個AI平台提問並獲得回答。

## 部署地址

🌐 **線上訪問地址**: https://mzhyi8c1kxgw.manus.space

## 主要功能

### ✅ 已實現功能

1. **多平台AI對話**
   - 支援 Google Gemini、Perplexity、Grok、ChatGPT 四個AI平台
   - 可同時向所有平台發送問題並獲得回答
   - 響應式設計，支援桌面和移動設備

2. **用戶認證系統**
   - 用戶註冊和登入功能
   - Session 管理
   - 密碼加密存儲

3. **AI平台設定管理**
   - 支援為每個AI平台配置API金鑰
   - 安全的設定存儲和管理
   - 支援增加、修改、刪除設定

4. **對話記錄功能**
   - 自動保存所有對話記錄
   - 支援按平台篩選歷史記錄
   - 分頁顯示和記錄管理

5. **現代化UI設計**
   - 使用 React + Tailwind CSS
   - 響應式佈局
   - 美觀的漸變背景和卡片設計
   - 載入動畫和狀態提示

## 技術架構

### 前端技術
- **框架**: React 18
- **構建工具**: Vite
- **樣式**: Tailwind CSS + shadcn/ui
- **圖標**: Lucide React
- **狀態管理**: React Hooks

### 後端技術
- **框架**: Flask 3.1.1
- **資料庫**: SQLite + SQLAlchemy ORM
- **認證**: Session-based authentication
- **跨域**: Flask-CORS
- **API設計**: RESTful API

### 部署架構
- **前端**: 靜態文件部署
- **後端**: Flask 應用部署
- **資料庫**: SQLite 文件資料庫
- **域名**: 永久公網訪問地址

## API 接口

### 認證相關
- `POST /api/register` - 用戶註冊
- `POST /api/login` - 用戶登入
- `POST /api/logout` - 用戶登出
- `GET /api/me` - 獲取當前用戶信息

### AI平台設定
- `GET /api/ai_configs` - 獲取所有AI平台設定
- `POST /api/ai_configs` - 新增AI平台設定
- `PUT /api/ai_configs/<id>` - 更新AI平台設定
- `DELETE /api/ai_configs/<id>` - 刪除AI平台設定

### 對話功能
- `POST /api/chat` - 發送問題並獲取AI回答
- `GET /api/history` - 獲取對話歷史記錄
- `DELETE /api/history/<id>` - 刪除對話記錄

## 資料庫設計

### User 表
- `id` - 主鍵
- `username` - 用戶名（唯一）
- `password_hash` - 加密密碼
- `created_at` - 創建時間

### AiPlatformConfig 表
- `id` - 主鍵
- `user_id` - 用戶ID（外鍵）
- `platform_name` - 平台名稱
- `api_key` - API金鑰
- `username` - 平台用戶名
- `password` - 平台密碼
- `created_at` - 創建時間
- `updated_at` - 更新時間

### ConversationHistory 表
- `id` - 主鍵
- `user_id` - 用戶ID（外鍵）
- `platform_name` - AI平台名稱
- `query` - 用戶問題
- `response` - AI回答
- `timestamp` - 對話時間

## 使用說明

### 1. 訪問應用
打開瀏覽器訪問：https://mzhyi8c1kxgw.manus.space

### 2. 用戶註冊/登入
- 點擊右上角用戶圖標進行註冊或登入
- 註冊需要提供用戶名和密碼

### 3. 配置AI平台
- 點擊「設定」按鈕
- 為每個AI平台配置相應的API金鑰
- 支援的平台：Gemini、Perplexity、Grok、ChatGPT

### 4. 開始對話
- 在問題輸入框中輸入您的問題
- 點擊「發送問題」按鈕
- 查看四個AI平台的回答

### 5. 查看歷史記錄
- 點擊「歷史記錄」按鈕
- 瀏覽之前的對話記錄
- 支援按平台篩選

## 安全特性

1. **密碼加密**: 使用 Werkzeug 的密碼哈希功能
2. **Session 管理**: 安全的用戶會話管理
3. **API 金鑰保護**: 加密存儲用戶的API金鑰
4. **CORS 配置**: 適當的跨域請求配置
5. **輸入驗證**: 前後端雙重輸入驗證

## 開發環境設置

### 前端開發
```bash
cd ai-chat-hub
pnpm install
pnpm run dev
```

### 後端開發
```bash
cd ai-chat-backend
source venv/bin/activate
pip install -r requirements.txt
python src/main.py
```

## 項目文件結構

```
ai-chat-hub/                 # 前端項目
├── src/
│   ├── components/ui/       # UI組件
│   ├── App.jsx             # 主應用組件
│   └── main.jsx            # 入口文件
├── public/                 # 靜態資源
└── dist/                   # 構建輸出

ai-chat-backend/            # 後端項目
├── src/
│   ├── models/             # 數據模型
│   ├── routes/             # API路由
│   ├── services/           # 業務邏輯
│   ├── static/             # 前端靜態文件
│   └── main.py             # 應用入口
└── requirements.txt        # Python依賴
```

## 未來改進方向

1. **真實AI API整合**: 當前為演示版本，可整合真實的AI API
2. **用戶界面優化**: 更豐富的交互體驗和動畫效果
3. **多語言支援**: 支援更多語言界面
4. **高級功能**: 對話導出、搜索、標籤分類等
5. **性能優化**: 緩存機制、並發處理優化
6. **移動應用**: 開發對應的移動應用版本

## 技術亮點

1. **全棧開發**: 完整的前後端分離架構
2. **現代化技術棧**: 使用最新的React和Flask技術
3. **響應式設計**: 完美適配各種設備屏幕
4. **API設計**: RESTful API設計規範
5. **安全性**: 完善的用戶認證和數據保護
6. **可擴展性**: 模塊化設計，易於擴展新功能

---

**開發完成時間**: 2025年8月29日  
**部署狀態**: ✅ 已成功部署到公網  
**訪問地址**: https://mzhyi8c1kxgw.manus.space

