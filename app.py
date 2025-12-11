import streamlit as st
from transformers import pipeline

# 設定頁面配置
st.set_page_config(
    page_title="AI 文章偵測器",
    page_icon="🤖",
    layout="centered"
)

# 標題與說明
st.title("🤖 AI vs Human 文章偵測器")
st.markdown("""
輸入一段文字，模型將分析該文本是由 **AI (如 ChatGPT)** 生成的，還是 **人類** 撰寫的。

> ⚠️ **注意：** 此模型 (`roberta-base-openai-detector`) 主要針對 **英文** 文本訓練。
> 輸入 **中文** 可能會因為模型無法理解語意與特徵，導致準確度極低（通常會誤判為人類撰寫）。
> **建議輸入英文文章以獲得最佳測試效果。**
""")

# 側邊欄：設定
with st.sidebar:
    st.header("⚙️ 設定")
    
    # 語言模型選擇
    model_option = st.selectbox(
        "選擇偵測語言/模型",
        ("English (預設)", "Chinese (中文專用)"),
        help="英文使用 roberta-base-openai-detector\n中文使用 yuchuantian/AIGC_detector_zhv2"
    )
    
    st.markdown("---")
    st.header("關於本工具")
    st.write("這是一個基於 Transformers 模型的簡單 AI 偵測工具。")
    if model_option == "English (預設)":
        st.write("目前模型：`roberta-base-openai-detector`")
        st.info("適用於英文文本。")
    else:
        st.write("目前模型：`yuchuantian/AIGC_detector_zhv2`")
        st.info("適用於中文文本。")
    
    st.warning("注意：AI 偵測器結果僅供參考，並非 100% 準確。")

# 定義模型資訊
MODELS = {
    "English (預設)": "Hello-SimpleAI/chatgpt-detector-roberta",
    "Chinese (中文專用)": "yuchuantian/AIGC_detector_zhv2"
}

# 緩存模型載入
@st.cache_resource
def load_model(model_name):
    # 建立 pipeline
    pipe = pipeline("text-classification", model=model_name)
    return pipe

# 根據選擇載入對應模型
current_model_name = MODELS[model_option]

with st.spinner(f'正在載入模型 {current_model_name}... (初次執行需下載)'):
    try:
        classifier = load_model(current_model_name)
    except Exception as e:
        st.error(f"模型載入失敗: {e}")
        st.stop()

# 用戶輸入區
st.write(f"### 📝 文章輸入 ({'英文' if 'English' in model_option else '中文'})")
text_input = st.text_area("請在此貼上文章內容:", height=200, help="支援 Ctrl+Enter 快速執行")

# 增加一點間距
st.write("") 
st.write("") 

if st.button("開始偵測 🔍", use_container_width=True):
    if not text_input.strip():
        st.warning("請先輸入一些文字！")
    else:
        with st.spinner('分析中...'):
            try:
                # 截取文字長度
                processed_text = text_input[:1500] 
                
                # 執行預測
                results = classifier(processed_text)
                
                # 解析結果 (不同模型可能回傳不同 label)
                top_result = results[0]
                label = top_result['label']
                score = top_result['score']
                
                # 統一邏輯判斷
                # OpenAI Model: 'Fake' (AI), 'Real' (Human)
                # Chinese Model: 通常 'LABEL_0' 或 'LABEL_1'。
                # 根據 yuchuantian/AIGC_detector_zhv2 的文檔或慣例，我們需要判斷。
                # 假設: LABEL_1 = AI, LABEL_0 = Human (這是一般慣例，若相反可調整)
                
                is_ai = False
                
                if 'Fake' in label:
                    is_ai = True
                elif label == 'LABEL_1': # 常見 AI Label
                    is_ai = True
                elif label == 'LABEL_0': # 常見 Human Label
                    is_ai = False
                elif 'Real' in label:
                    is_ai = False
                else:
                    #  fallback
                    if score > 0.5: is_ai = True

                # 計算顯示用的機率
                confidence = score * 100
                
                # 如果是 AI
                if is_ai:
                    ai_prob = confidence
                    human_prob = 100 - confidence
                    result_text = "⚠️ 高度疑似 AI 生成"
                    result_color = "red"
                else:
                    # 如果判斷是 Human，但 score 是對應該 label 的信心分數
                    # 例如 label=Real, score=0.99 -> Human=99%
                    human_prob = confidence
                    ai_prob = 100 - confidence
                    result_text = "✅ 判斷為人類撰寫"
                    result_color = "green"

                st.subheader("分析結果")
                
                col1, col2 = st.columns(2)
                
                st.markdown(f"### 判定: :{result_color}[{result_text}]")
                
                st.write(f"**AI 生成可能性:** {ai_prob:.2f}%")
                st.progress(int(ai_prob))
                
                st.write(f"**人類撰寫可能性:** {human_prob:.2f}%")
                st.progress(int(human_prob))
                
                with st.expander("查看詳細數據 (Raw Output)"):
                    st.json(results)
                    st.caption(f"使用模型: {current_model_name}")
                    
            except Exception as e:
                st.error(f"偵測過程中發生錯誤: {e}")

# 頁尾
st.markdown("---")
st.caption("HW5 作業示範 | 使用 Streamlit 與 Transformers")
