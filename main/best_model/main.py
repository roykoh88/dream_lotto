from TotalService.today_dream import get_haemong_from_luluddream
from TotalService.today_lucky_dream import get_naver_fortune_full
from TotalService.best_model import get_model
from TotalService import number_filter
import textwrap
from sklearn.preprocessing import LabelEncoder
import re
import torch
import pandas as pd
import numpy as np
import torch.nn.functional as F  # softmax 위해 import
import os

def user_info():
    #사용자 입력
    gender = input('성별을 입력하세요(남성/여성)').strip() or '남성'
    calendar = input('달력을 선택하세요 (양력/음력(평)/음력(윤))').strip() or '양력'
    year = input('출생년도를 입력하세요(예: 1988)').strip() or '1988'
    month = input('출생월을 입력하세요(예: 10)').strip() or '10'
    day = input('출생일을 입력하세요(예: 20)').strip() or '20'
    return gender, calendar, year, month, day

def what_is_your_dream():
    dream  = input("오늘은 어떤 꿈을 꾸셨나요?\n ") or '돼지가 우리집으로 날라들어왔어요'
    result = get_haemong_from_luluddream(dream)
    return result

if __name__ == '__main__':
    # 운세 가져오기
    try :
        gender, calendar, year, month, day = user_info()
        result = get_naver_fortune_full(gender, calendar, year, month, day)
    except Exception as e:
        print("오류 발생:", e)
        result = None

    if result is not None:
        max_width = 80  # 한 줄 최대 글자수
        for key, value in result.items():
            lucky = textwrap.fill(value, width=max_width)
            print(f"{key}: {lucky}\n")
    else:
        print("운세 정보를 가져오지 못했습니다.")
        
    # 꿈 해몽 가져오기
    
    try:
        dream = what_is_your_dream()
        if dream:
            print("\n[꿈 해몽 결과]")
            print(dream)
        else:
            print("꿈 해몽 정보를 가져오지 못했습니다.")
    except Exception as e:
        print("꿈 해몽 처리 중 오류 발생:", e)
    
    # 모델 불러오기
    try :
        tokenizer, model, device = get_model()
        
    except Exception as e:
        print("모델 불러오기 오류:", e)
        
    # 모델이 해몽 & 운세 전처리 
    
    # 텍스트 전처리
    def clean_text(text):
        text = text.strip()  # 앞뒤 공백 제거
            # 한글, 숫자, 공백, 마침표, 쉼표, 느낌표, 물음표만 남기기
        text = re.sub(r'[^가-힣0-9\s.,!?]', '', text)
        return text
        
    lucky_clean = clean_text(lucky)
    dream_clean = clean_text(dream)

    
    # 모델 실행
    
    # 감정 분류 대상
    texts = [lucky_clean, dream_clean]

    # 토크나이징
    inputs = tokenizer(texts, padding=True, truncation=True, return_tensors="pt")
    inputs = {k: v.to(device) for k, v in inputs.items()}

    # 모델 예측
    model.eval()
    with torch.no_grad():
        outputs = model(**inputs)
        logits = outputs.logits
        probs = F.softmax(logits, dim=1)  # 확률 계산
        # preds = torch.argmax(logits, dim=1)
        
    topk = 6  # 상위 6개 감정 출력
    topk_probs, topk_indices = torch.topk(probs, k=topk, dim=1)

    topk_indices_np = topk_indices.cpu().numpy()
    topk_probs_np = topk_probs.cpu().numpy()   

    # LabelEncoder 로드 (모델 학습 시 저장해둔 클래스 목록 사용)
    label_encoder = LabelEncoder()
    label_encoder.classes_ = [
            '가난한, 불우한', '감사하는', '걱정스러운', '고립된', '괴로워하는', '구역질 나는', '기쁨', '낙담한', '남의 시선을 의식하는',
            '노여워하는', '눈물이 나는', '느긋', '당혹스러운', '당황', '두려운', '마비된', '만족스러운', '방어적인', '배신당한', '버려진',
            '부끄러운', '분노', '불안', '비통한', '상처', '성가신', '스트레스 받는', '슬픔', '신뢰하는', '신이 난', '실망한', '악의적인',
            '안달하는', '안도', '억울한', '열등감', '염세적인', '외로운', '우울한', '자신하는', '조심스러운', '좌절한', '죄책감의',
            '질투하는', '짜증내는', '초조한', '충격 받은', '취약한', '툴툴대는', '편안한', '한심한', '혐오스러운', '혼란스러운',
            '환멸을 느끼는', '회의적인', '후회되는', '흥분', '희생된'
    ]  

    # # 예측 결과 해석
    # preds_np = preds.cpu().numpy().flatten().astype(int)

    # emotion_results = label_encoder.inverse_transform(preds_np)

    # print("\n[감정 분석 결과]")
    # print(f"운세 감정: {emotion_results[0]}")
    # print(f"꿈 해몽 감정: {emotion_results[1]}")
        # 결과 출력
    for i, (indices, probs) in enumerate(zip(topk_indices_np, topk_probs_np)):
        target = "운세 감정" if i == 0 else "꿈 해몽 감정"
        print(f"\n[{target}] 상위 {topk} 감정:")
        for idx, prob in zip(indices, probs):
            print(f"  - {label_encoder.classes_[idx]} ({prob:.3f})")
    
    # Random 함수 불러오기
    # 감정 리스트
    emotions_from_lucky = [label_encoder.classes_[idx] for idx in topk_indices_np[0]]
    emotions_from_dream = [label_encoder.classes_[idx] for idx in topk_indices_np[1]]
    
    # 번호 추천 결과 받기
final_numbers = number_filter.run(emotions_from_dream, emotions_from_lucky)

# DataFrame 변환 및 저장
new_df = pd.DataFrame(final_numbers)
new_df.index = [f'게임{i+1}' for i in range(len(new_df))]
new_df.columns = [f'번호{j+1}' for j in range(new_df.shape[1])]
file_path ="추천번호_5게임.xlsx"

if os.path.exists(file_path):
    old_df = pd.read_excel(file_path, index_col=0)
    combined_df = pd.concat([old_df, new_df], ignore_index=True)
else:
    combined_df = new_df
    
#저장 
combined_df.index = [f'게임{i+1}' for i in range(len(combined_df))]
combined_df.to_excel(file_path, index=True)

print("\n엑셀 파일 저장 완료(기존 데이터 추가): 추천번호_5게임.xlsx")