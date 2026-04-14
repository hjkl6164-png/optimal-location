import os
import streamlit as st
import pandas as pd

# 페이지 기본 설정
st.set_page_config(
    page_title="최적 입지 선정 대시보드",
    page_icon="📍",
    layout="wide"
)

# 데이터 경로 설정
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, 'data', 'processed', 'latest_data.csv')

@st.cache_data
def load_data():
    """전처리된 최신 데이터를 불러옵니다."""
    if os.path.exists(DATA_PATH):
        return pd.read_csv(DATA_PATH)
    else:
        # 데이터가 없을 경우 시연용 기본 데이터 반환
        return pd.DataFrame({
            'name': ['데이터 없음'],
            'score': [0]
        })

def main():
    st.title("📍 최적 입지 선정 프로젝트 대시보드")
    st.markdown("매일 자동으로 업데이트되는 데이터를 바탕으로 최적의 입지 조건을 분석합니다.")
    
    df = load_data()
    
    st.subheader("📊 입지 평가 점수")
    st.dataframe(df)
    
    if not df.empty and 'name' in df.columns and 'score' in df.columns:
        st.subheader("📈 지역별 점수 시각화")
        st.bar_chart(data=df, x='name', y='score')
        
if __name__ == "__main__":
    main()
