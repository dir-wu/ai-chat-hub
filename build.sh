#!/usr/bin/env bash
# exit on error
set -o errexit

# 1. 安裝 Python 依賴套件
pip install -r requirements.txt

# 2. 安裝前端依賴套件並打包
# (這裡假設您的前端檔案與後端在同一層級，如果不是請調整路徑)
# 如果您使用 npm, 將 pnpm 改為 npm
# npm install
# npm run build
pnpm install
pnpm run build

# 3. 將打包好的前端檔案移動到後端指定的 static 資料夾
# Flask 預設會從名為 'static' 的資料夾提供檔案
cp -a dist/. src/static/