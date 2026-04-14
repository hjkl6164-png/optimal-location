# 최적 입지 선정 프로젝트 (Optimal Location Selection)

이 프로젝트는 최적의 입지 조건을 분석하고 시각화하는 파이썬 기반 데이터 대시보드 프로젝트입니다.

## 아키텍처 및 기술 스택
- **데이터 수집:** Python (BeautifulSoup, Requests 등)
- **자동화:** GitHub Actions (매일 일정 시간에 자동으로 데이터 수집 및 업데이트)
- **대시보드:** Streamlit (웹 대시보드로 시각화)
- **데이터 분석:** Pandas

## 디렉토리 구조
```
optimal_location/
├── .github/workflows/  # 자동화 파이프라인 (GitHub Actions)
├── data/               # 데이터 저장소 (raw, processed)
├── dashboard/          # Streamlit 대시보드 코드
├── src/                # 데이터 수집 및 전처리 소스 코드
├── requirements.txt    # 패키지 의존성 파일
└── README.md
```

## 실행 방법
```bash
# 환경 설정 및 패키지 설치
pip install -r requirements.txt

# Streamlit 대시보드 실행
streamlit run dashboard/app.py
```
