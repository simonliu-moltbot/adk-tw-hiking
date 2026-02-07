# Taiwan Hiking Trail Agent (台灣步道嚮導)

## 🇹🇼 簡介 (Introduction)
這是一個基於 Google ADK (Agent Development Kit) 開發的 AI 代理人，專門協助使用者尋找適合的台灣登山步道。
它可以根據您的需求（難度、地區、景觀）推薦步道，並提供詳細資訊。

This is an AI agent built with Google ADK (Agent Development Kit), designed to help users find suitable hiking trails in Taiwan.
It can recommend trails based on your preferences (difficulty, region, scenery) and provide detailed information.

## ✨ 功能 (Features)
- **搜尋步道 (Search Trails)**: 透過關鍵字（如「海景」、「輕鬆」）或地區搜尋。
- **步道詳情 (Trail Details)**: 獲取步道長度、難度、預估時間與特色。
- **推薦系統 (Recommendations)**: 根據難度分級推薦適合的步道。

- **Search**: Find trails by keywords or location.
- **Details**: Get trail length, difficulty, time, and features.
- **Recommendations**: Suggest trails based on difficulty level.

## 🛠️ 安裝與執行 (Installation & Usage)

### 前置需求 (Prerequisites)
- Docker
- Google Cloud API Key (Gemini)

### 設定環境變數 (Environment Variables)
請建立 `.env` 檔案並填入您的 API Key：
Create a `.env` file and add your API Key:

```bash
GOOGLE_API_KEY=your_api_key_here
```

### 使用 Docker 執行 (Run with Docker)

1. **建置映像檔 (Build Image)**
   ```bash
   make build
   ```

2. **啟動服務 (Start Service)**
   ```bash
   make run
   ```
   服務將啟動於 `http://localhost:8000` (ADK Web UI)。

### 本地開發 (Local Development)

1. **安裝依賴 (Install Dependencies)**
   ```bash
   pip install -r requirements.txt
   ```

2. **啟動開發伺服器 (Start Dev Server)**
   ```bash
   adk web . --reload_agents
   ```

## 📂 專案結構 (Project Structure)
- `adk_tw_hiking/`: 核心程式碼 (Core Code)
  - `agent.py`: Agent 定義與設定 (Agent Definition)
  - `tools.py`: 工具函式庫 (Tool Functions)
- `Dockerfile`: Docker 建置檔
- `Makefile`: 快速指令

## 🔗 相關資源 (Resources)
- [Google ADK Documentation](https://github.com/google/adk)
- [林業及自然保育署 (Forestry and Nature Conservation Agency)](https://recreation.forest.gov.tw/)
