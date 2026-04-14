import os
import time
import pandas as pd
from datetime import datetime

# 데이터 저장 디렉토리 생성
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DATA_DIR = os.path.join(BASE_DIR, 'data', 'raw')
PROCESSED_DATA_DIR = os.path.join(BASE_DIR, 'data', 'processed')

os.makedirs(RAW_DATA_DIR, exist_ok=True)
os.makedirs(PROCESSED_DATA_DIR, exist_ok=True)

def collect_data():
    """웹 스크래핑 또는 API 호출을 통해 데이터를 수집하는 함수"""
    print(f"[{datetime.now()}] 데이터 수집 시작...")
    
    # 예시 데이터 생성 (실제 데이터 수집 로직으로 대체 필요)
    sample_data = {
        'location_id': [1, 2, 3],
        'name': ['강남구', '서초구', '송파구'],
        'score': [95, 90, 88],
        'collected_at': [datetime.now().strftime('%Y-%m-%d %H:%M:%S')] * 3
    }
    
    df = pd.DataFrame(sample_data)
    
    # Raw Data 저장
    today_str = datetime.now().strftime("%Y%m%d")
    raw_file_path = os.path.join(RAW_DATA_DIR, f'raw_data_{today_str}.csv')
    df.to_csv(raw_file_path, index=False, encoding='utf-8-sig')
    print(f"데이터 수집 완료: {raw_file_path}")
    
    return df

def preprocess_data(df):
    """수집된 데이터를 대시보드 용도로 전처리하는 함수"""
    print(f"[{datetime.now()}] 데이터 전처리 시작...")
    
    # 예시: 단순 복사 (실제 전처리 로직으로 대체 필요)
    processed_df = df.copy()
    
    # Processed Data 저장 (대시보드는 주로 이 파일을 참조)
    processed_file_path = os.path.join(PROCESSED_DATA_DIR, 'latest_data.csv')
    processed_df.to_csv(processed_file_path, index=False, encoding='utf-8-sig')
    print(f"데이터 전처리 완료: {processed_file_path}")

if __name__ == "__main__":
    df = collect_data()
    preprocess_data(df)
