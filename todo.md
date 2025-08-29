## 任務清單

### 階段 1: 分析需求並設計網站架構
- [x] 確定前端技術棧 (React)
- [x] 確定後端技術棧 (Flask)
- [x] 確定資料庫方案 (SQLite)
- [x] 設計資料庫模型 (使用者、對話紀錄、AI平台設定)
- [x] 設計API接口

### 階段 2: 創建前端界面
- [x] 設置 React 專案
- [x] 開發主頁面佈局 (橫幅、四個AI區塊)
- [x] 實現問題輸入框和提交按鈕
- [x] 實現AI回答顯示區域
- [x] 實現帳號管理界面
- [x] 實現對話紀錄顯示界面

### 階段 3: 開發後端API服務
- [x] 設置 Flask 專案
- [x] 創建資料庫連線
- [x] 實現使用者認證API (登入、註冊)
- [x] 實現AI平台設定API (增、刪、改、查)
- [x] 實現對話紀錄API (儲存、讀取)

### 階段 4: 整合AI平台API
- [x] 整合 GEMINI API
- [x] 整合 Perplexity API
- [x] 整合 GROK API
- [x] 整合 ChatGPT API
- [x] 實現多平台同時呼叫AI API的邏輯

### 階段 5: 實現帳號記憶和對話記錄功能
- [x] 實現使用者帳號加密儲存
- [x] 實現對話紀錄儲存與讀取

### 階段 6: 本地測試和調試
- [ ] 測試前端界面功能
- [ ] 測試後端API功能
- [ ] 測試AI平台整合功能
- [ ] 測試帳號記憶和對話記錄功能

### 階段 7: 部署到公網
- [x] 部署 Flask 後端服務
- [x] 部署 React 前端應用
- [x] 配置反向代理 (如果需要)
- [x] 確保服務可公開訪問




### 資料庫模型設計

#### User 表
- `id` (INTEGER PRIMARY KEY)
- `username` (TEXT UNIQUE NOT NULL)
- `password` (TEXT NOT NULL)

#### AiPlatformConfig 表
- `id` (INTEGER PRIMARY KEY)
- `user_id` (INTEGER NOT NULL, FOREIGN KEY REFERENCES User(id))
- `platform_name` (TEXT NOT NULL, UNIQUE(user_id, platform_name))
- `api_key` (TEXT)
- `username` (TEXT)
- `password` (TEXT)

#### ConversationHistory 表
- `id` (INTEGER PRIMARY KEY)
- `user_id` (INTEGER NOT NULL, FOREIGN KEY REFERENCES User(id))
- `platform_name` (TEXT NOT NULL)
- `query` (TEXT NOT NULL)
- `response` (TEXT NOT NULL)
- `timestamp` (DATETIME DEFAULT CURRENT_TIMESTAMP)

### API 接口設計

#### 使用者認證
- `POST /api/register` (註冊)
- `POST /api/login` (登入)

#### AI 平台設定
- `GET /api/ai_configs` (獲取所有設定)
- `POST /api/ai_configs` (新增設定)
- `PUT /api/ai_configs/<id>` (更新設定)
- `DELETE /api/ai_configs/<id>` (刪除設定)

#### AI 對話
- `POST /api/chat` (發送問題並獲取多平台回答)

#### 對話紀錄
- `GET /api/history` (獲取所有對話紀錄)
- `DELETE /api/history/<id>` (刪除單條對話紀錄)


