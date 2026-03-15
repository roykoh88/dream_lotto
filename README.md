# 운세·꿈 해몽 기반 로또 번호 추천

운세와 꿈 해몽 텍스트를 수집하고, 감정 분석 모델로 감정을 추출한 뒤, 감정–숫자 매핑을 이용해 로또 번호 5게임을 추천하는 파이프라인 프로젝트입니다.

---

## 주요 기능

- **네이버 오늘의 운세** 수집 (Selenium)
- **룰드드림(luluddream)** 꿈 해몽 수집 (Selenium)
- **KLUE-RoBERTa** 기반 감정 분류 (58개 감정, 상위 6개 출력)
- **감정–숫자 매핑**으로 1~45번 중 6개 × 5게임 생성
- 결과 저장: `추천번호_5게임.xlsx`
- 번호 분포 분석: 엔트로피, 등장 횟수 시각화
- 당첨 번호와 비교 백테스트 (노트북)

---

## 프로젝트 구조

```
project_2/
├── README.md
├── main/
│   ├── best_model/              # 핵심 실행·모델
│   │   ├── main.py              # 전체 파이프라인 실행
│   │   ├── entropy.py           # 추천 번호 분포 엔트로피·시각화
│   │   ├── number_percentage.py # 번호별 등장 횟수 시각화
│   │   ├── TotalService/
│   │   │   ├── today_dream.py       # 룰드드림 해몽 크롤링
│   │   │   ├── today_lucky_dream.py # 네이버 운세 크롤링
│   │   │   ├── best_model.py        # 감정 분류 모델 로드
│   │   │   └── number_filter.py     # 감정→번호 매핑, 5게임 생성
│   │   ├── config/              # 모델·토크나이저 설정
│   │   ├── tokenizer.json, vocab.txt, special_tokens_map.json
│   │   └── *.ipynb              # 실험·평가 노트북
│   ├── Code/                    # 실험용 노트북
│   │   ├── klue-roberta.ipynb
│   │   ├── dreamSelenium.ipynb, dreamSelenium_today.ipynb
│   │   └── luckyDream.ipynb
│   └── data/                    # 학습·분석용 데이터
│       ├── 프로젝트 데이터_감성대화말뭉치/
│       ├── 해몽 데이터.csv
│       └── 데이터프레임버전후처리코드.ipynb
└── yjkoh/                       # 분석·테스트
    ├── lotto_result.ipynb       # 당첨 번호와 추천 번호 백테스트
    ├── numberFilter_exe.ipynb
    └── lotto_test.xlsx
```

---

## 실행 방법

### 1. 환경 준비

- Python 3.8+
- Chrome 브라우저 (Selenium용)
- ChromeDriver (Chrome 버전에 맞게 PATH에 설치)

### 2. 의존성 설치

```bash
pip install torch transformers pandas numpy scikit-learn selenium openpyxl scipy matplotlib
```

### 3. 메인 파이프라인 실행

```bash
cd main/best_model
python main.py
```

실행 시 다음을 순서대로 입력합니다.

1. **성별** (남성/여성)
2. **달력** (양력/음력(평)/음력(윤))
3. **생년월일** (년, 월, 일)
4. **오늘 꿈** (예: 돼지가 우리집으로 날라들어왔어요)

결과는 같은 디렉터리의 `추천번호_5게임.xlsx`에 저장됩니다 (기존 파일이 있으면 이어서 추가).

### 4. 번호 분포 분석 (선택)

```bash
cd main/best_model
python entropy.py          # 엔트로피 + 빈도 막대그래프
python number_percentage.py # 번호별 등장 횟수 시각화
```

---

## 경로 설정 (중요)

일부 코드에 **리눅스 절대 경로**가 하드코딩되어 있습니다.  
Windows 또는 다른 환경에서 실행할 때는 아래 파일들의 경로를 프로젝트 루트 기준으로 수정하세요.

| 파일 | 수정 대상 |
|------|-----------|
| `main/best_model/TotalService/number_filter.py` | `mind_point.xlsx`, `mind_detail.xlsx` 경로 |
| `main/best_model/TotalService/best_model.py` | 모델·토크나이저 디렉터리 경로 |
| `main/best_model/entropy.py` | `추천번호_5게임.xlsx` 경로 |

예: `/home/alpaco/project_2/...` → `e:\alpaco\project_2\project_2\...` 또는 상대 경로로 변경.

---

## 처리 흐름 요약

```
[사용자 입력] 성별, 생년월일, 꿈 내용
       ↓
[데이터 수집] 네이버 운세 + 룰드드림 해몽 (Selenium)
       ↓
[감정 분석] KLUE-RoBERTa → 운세·해몽 각각 상위 6개 감정
       ↓
[번호 생성] 감정–숫자 매핑(mind_point.xlsx) → 교집합 우선 + 나머지 랜덤
       ↓
[출력] 6개 번호 × 5게임 → 추천번호_5게임.xlsx
```

---

## 데이터 파일

- **mind_point.xlsx**  
  감정별 추천 번호 3개(첫번째, 두번째, 세번째).  
  `number_filter.py`에서 사용하며, 프로젝트 내에 없으면 경로를 맞춰 준비해야 합니다.

- **mind_detail.xlsx**  
  감정·숫자·상징(해석).  
  `number_filter.py`에서 상징 설명 출력 시 사용합니다.

- **감성대화말뭉치**  
  `main/data/` 아래 Training/Validation JSON·CSV.  
  감정 분류 모델 학습용 데이터입니다.

---

## 라이선스 및 주의사항

- 네이버 운세, 룰드드림 등 외부 사이트 크롤링은 해당 서비스 이용약관을 확인한 뒤 사용하세요.
- 이 추천은 재미 목적이며, 당첨을 보장하지 않습니다.
