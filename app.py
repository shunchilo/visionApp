# 從 Streamlit Secrets 讀取金鑰，確保安全
client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])