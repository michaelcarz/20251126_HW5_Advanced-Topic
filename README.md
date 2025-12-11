# HW5 - AI 文章偵測器

## 專案說明
這是一個簡單的 AI vs Human 文章分類工具，使用 Streamlit 作為介面，並串接 Hugging Face Transformers 的預訓練模型進行判斷。本工具支援英文及中文偵測模式，讓使用者可以切換不同語言的模型進行測試。

## 功能特色
*   **語言模式切換**：可選擇「English (預設)」模式或「Chinese (中文專用)」模式。
    *   **English 模式**：使用 `Hello-SimpleAI/chatgpt-detector-roberta` 模型，針對英文文本的 AI 偵測進行優化。
    *   **Chinese 模式**：使用 `yuchuantian/AIGC_detector_zhv2` 模型，支援中文文本的 AI 偵測。
*   **即時判斷**：輸入文本後，立即顯示 AI 生成與人類撰寫的機率百分比。
*   **視覺化呈現**：使用進度條直觀展示判斷結果。
*   **詳細數據**：可展開查看模型的原始輸出結果。

## 模型與其限制說明
*   **英文模型 (`Hello-SimpleAI/chatgpt-detector-roberta`)**：
    *   此模型為較新的 AI 偵測器，針對現代 LLM（如 ChatGPT）生成的英文文本有較好的判斷效果。
    *   **注意**：AI 偵測器仍有其極限，特別是當 AI 文本經過修改或模仿人類寫作非常成功時，偵測難度會大幅增加。模型也可能將寫作風格非常標準、嚴謹的人類文本誤判為 AI 生成。
*   **中文模型 (`yuchuantian/AIGC_detector_zhv2`)**：
    *   此模型專為中文 AIGC 偵測訓練。
    *   **注意**：相較於英文模型，中文 AI 偵測的開源模型相對較少，且效果可能因文本類型而異。
*   **共同限制**：所有 AI 偵測器都非 100% 準確，結果僅供參考，主要基於模型在訓練時學習到的文本特徵進行判斷。

## 檔案結構
-   `app.py`: 主程式碼，包含 Streamlit UI 和模型載入/判斷邏輯。
-   `requirements.txt`: 專案所有 Python 依賴套件列表。
-   `README.md`: 專案說明文件（即您現在閱讀的這份）。
-   `.gitignore`: Git 忽略文件，用於排除不需要上傳到 GitHub 的檔案和資料夾。

## 安裝與執行 (本地環境)

1.  **確保 Conda 環境已啟用** (例如: `conda activate iot`)。
2.  **安裝必要套件**：
    ```bash
    pip install -r requirements.txt
    ```
    *   **注意**：初次執行時，Hugging Face 模型會自動下載。
3.  **啟動應用程式**：
    ```bash
    streamlit run app.py
    ```
    *   應用程式將在您的瀏覽器中自動開啟。

## 部署至 Streamlit Cloud
1.  將本專案的程式碼 (包含 `app.py`, `requirements.txt`, `README.md`, `.gitignore`) 上傳至您的 GitHub Repository。
2.  前往 [Streamlit Cloud](https://share.streamlit.io/)。
3.  點擊 "New app"，選擇您的 GitHub Repository 和 `app.py` 作為主文件。
4.  等待部署完成，您將獲得一個公開的 Streamlit App 連結。

## 共同要求 (來自作業說明)
*   **ChatGPT / AI Agent 對話過程**：需附上你開發過程中與 Agent 的對話紀錄（PDF 或 Markdown）。
*   **GitHub**：程式碼與檔案需放置於 GitHub Repository。
*   **Streamlit.app Demo**：每一題都需提供可正常運作的 Streamlit demo 連結。

---
**HW5 作業示範 | 使用 Streamlit 與 Transformers**