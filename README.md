![AI 產品經理 – Thaleia Chen](cover-thaleia-chen.png)

# AI 產品經理 – 技術型作品集  
**作者：** Thaleia Chen  
**核心領域：** AI 產品管理 • 資料流程設計 • API 整合 • 技術文件撰寫

---

## 📑 目錄
1. 概要說明  
2. 核心能力  
3. AI 產品開發的技術思維  
4. 系統流程圖  
5. 專案結構  
6. 環境與依賴  
7. 模組一：資料清理與驗證  
8. 模組二：摘要 API 驗證  
9. 模組三：端到端 AI Pipeline  
10. 產品管理重點  
11. 聯絡方式  

---

## 1. 概要說明
本作品集展示 AI 產品經理在技術與流程規劃上的能力，著重於：

- 資料前處理與驗證  
- API 參數協議（contract）確認  
- 生成式 AI（LLM）摘要流程驗證  
- 可用於跨部門溝通的技術文件  

---

## 2. 核心能力

### 產品與執行能力
- 需求拆解與結構化  
- KPI 導向的決策  
- 系統/流程邏輯建立  
- 與工程、業務、Presales、Vendor 的協作與溝通  

### AI 與資料能力
- LLM 資料/模型輸出理解  
- 資料清洗與欄位標準化  
- API Request/Response 驗證  
- 錯誤處理與風險控管  

### 技術素養
- Python（pandas、requests）  
- API payload/schema 設計  
- CSV dataset 產製  
- 技術文件撰寫  

---

## 3. AI 產品開發的技術思維

### Data → Model → Output
- 定義輸入資料欄位與 schema  
- 明確 API 行為與回傳  
- 評估 LLM 輸出是否能被產品採用  

### API 協議化（Contract）
- 必填/選填參數  
- JSON 結構  
- 錯誤碼與例外情境  

### 協作導向技術文件
本 README 的結構可同時提供工程、業務及 Vendor 使用。

---

## 4. 系統流程圖

```mermaid
flowchart LR
    A[原始 CSV 資料] --> B[資料清理<br/>data_cleaning_transactions.py]
    B --> C[標準化資料]
    C --> D[LLM 摘要 API<br/>text_summarizer_api.py]
    D --> E[逐筆摘要輸出]
    E --> F[端到端 Pipeline<br/>feedback_summary_pipeline.py]
    F --> G[最終結構化輸出]
```

---

## 5. 專案結構

```
AI-PM-Portfolio_CH
├── cover-thaleia-chen.png
├── README.md
├── data_cleaning_transactions.py
├── text_summarizer_api.py
└── feedback_summary_pipeline.py
```

---

## 6. 環境與依賴

```
python3.x
pip install pandas requests
```

依賴套件：
- pandas  
- requests  
- CSV  

---

## 7. 模組一：資料清理與驗證（data_cleaning_transactions.py）

### 目標
將原始資料清洗、標準化成可用格式。

### 功能
- 載入資料  
- 移除錯誤或遺漏值  
- 日期格式轉換  
- 匯出標準化 dataset  

### 輸入欄位

| 欄位名稱        | 型態   | 說明               |
|-----------------|--------|--------------------|
| transaction_id  | string | 交易唯一識別碼     |
| customer_id     | string | 客戶 ID            |
| amount          | float  | 交易金額           |
| date            | string | 日期（YYYY-MM-DD） |

---

## 8. 模組二：摘要 API 驗證（text_summarizer_api.py）

### 目標
確認內容摘要 API 的行為、參數、回傳格式是否正確。

### 驗證項目
- Auth header  
- Payload schema  
- Status code  
- JSON 格式  
- Summary 欄位是否存在  

### API 協議範例

**Request**
```json
{
  "text": "<string>",
  "max_words": 80
}
```

**Response**
```json
{
  "summary": "<string>"
}
```

---

## 9. 模組三：端到端 AI Pipeline（feedback_summary_pipeline.py）

### 目標
展示完整 AI 流程：資料 → API → 結果匯出。

### 流程
1. 載入 dataset  
2. 呼叫摘要 API  
3. 逐筆加入 summary  
4. 匯出 CSV  

---

## 10. 產品管理重點

- 需求轉技術規格  
- 跨部門溝通  
- POC/流程設計  
- API 驗證  
- 上線前風險控管  

---

## 11. 聯絡方式
**Thaleia Chen — AI 產品經理**

