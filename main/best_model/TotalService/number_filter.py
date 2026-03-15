import pandas as pd
import random

def get_numbers_from_emotions(mind_1, mind_2, emotion_dict):
    number_list1 = [emotion_dict[m] for m in mind_1 if m in emotion_dict]
    number_list2 = [emotion_dict[m] for m in mind_2 if m in emotion_dict]

    # numbers_1 = [num for sublist in number_list1 for num in sublist]
    # numbers_2 = [num for sublist in number_list2 for num in sublist]

    return number_list1, number_list2, # numbers_1, numbers_2

def run(mind_1, mind_2):
    
    #감정에 관한 번호 불러오기
    df = pd.read_excel('/home/alpaco/project_2/RK/code/original/best_model/mind_point.xlsx')[['감정', '첫번째', '두번째', '세번째']]

    # 감정 상세내용 불러오기
    mind_detail = pd.read_excel('/home/alpaco/project_2/RK/code/original/best_model/mind_detail.xlsx')[['감정', '숫자', '상징']]

    # 감정 번호 담기(리스트 VS 딕셔너리)
    # # 리스트로 묶기
    # df['번호리스트'] = df[['첫번째', '두번째', '세번째']].values.tolist()

    # # 불필요한 열 제거 (선택)
    # emotion_list = df[['감정', '번호리스트']]

    # print(emotion_list)

    # 딕셔너리로 변환
    emotion_dict = {
        row['감정']: [row['첫번째'], row['두번째'], row['세번째']]
        for _, row in df.iterrows()
    }
    
    #number_list1, number_list2 = get_numbers_from_emotions(mind_1, mind_2)
    number_list1, number_list2 = get_numbers_from_emotions(mind_1, mind_2, emotion_dict) 

    # # 불러올 감정 6개 변수 선언
    # # 해몽
    # mind_1 = ['분노', '기쁨', '당황', '남의 시선을 의식하는', '부끄러운', '가난한 불우한']

    # # 오늘의 운세
    # mind_2 = ['후회되는', '기쁨', '환멸을 느끼는', '열등감', '부끄러운', '감사하는']

    # print(f'mind_1:{mind1}') 
    # print(f'mind_2:{mind2}')

    # 해몽
    selected_number_1 = set()

    for numbers in number_list1:
        candidates = list(set(numbers) - selected_number_1)  # 중복 제거
        if candidates:
            choice = random.choice(candidates)
            selected_number_1.add(choice)
            print(choice, end='  ')

    # 결과 출력
    print()
    print("mind_1 : ", sorted(selected_number_1))

    # 오늘의 운세
    selected_number_2 = set()

    for numbers in number_list2:
        candidates = list(set(numbers) - selected_number_2)  # 중복 제거
        if candidates:
            choice = random.choice(candidates)
            selected_number_2.add(choice)
            print(choice, end='  ')

    # 결과 출력
    print()
    print("mind_2 : ", sorted(selected_number_2))

    #mind 1과 mind2 감정 번호 출력
    print("mind_1 : ", sorted(selected_number_1))
    print("mind_2 : ", sorted(selected_number_2))

    #2개의 리스트에서 중복 되는 숫자 찾기 
    # 중복이 된다는 것은 그만큼의 번호의 성향이 크다는 것을 의미

    # 중복되는 숫자 찾기
    duplicates = list(set(selected_number_1) & set(selected_number_2))

    print(duplicates)

    # 중복 숫자가 포함된 인덱스 구하기
    def find_indices_containing(numbers_list, duplicates):
        index_dict = {}
        for i, sublist in enumerate(numbers_list):
            for num in duplicates:
                if num in sublist:
                    index_dict.setdefault(num, []).append(i)
        return index_dict

    # 중복 숫자가 포함된 인덱스의 감정 구하기
    def find_emotions_containing(numbers_list, mind_list, duplicates):
        result = {}
        for i, sublist in enumerate(numbers_list):
            for num in duplicates:
                if num in sublist:
                    result.setdefault(num, []).append(mind_list[i])
        return result


    # 결과
    indices_1 = find_indices_containing(number_list1, duplicates)
    indices_2 = find_indices_containing(number_list2, duplicates)

    emotions_1 = find_emotions_containing(number_list1, mind_1, duplicates)
    emotions_2 = find_emotions_containing(number_list2, mind_2, duplicates)

    print("해몽")
    print("-"*10) 
    # 중복 숫자가 mind_1 어디 인덱스에서 뽑혔는지 감정 출력
    for num in duplicates:
        print(f"숫자 {num} → 인덱스 {indices_1.get(num)}")
        
    print("-"*30)    
    print("중복 숫자가 선택된 mind_1 감정:")
    print("-"*30)

    for num, emotions in emotions_1.items():
        print(f"숫자 {num} → 포함된 감정들: {emotions}")   
    
    print("#"*80) 
    print("\n오늘의 운세")
    print("-"*10) 

    # 중복 숫자가 mind_1 어디 인덱스에서 뽑혔는지 감정 출력
    for num in duplicates:
        print(f"숫자 {num} → 인덱스 {indices_2.get(num)}")

    print("-"*30) 
    print("중복 숫자가 선택된 mind_2 감정:")
    print("-"*30) 
    for num, emotions in emotions_2.items():
        print(f"숫자 {num} → 포함된 감정들: {emotions}")    

    # [33, 42, 29] 이 숫자나옴  

    print("해몽 : ", emotions_1)
    print("오늘의 운세 :",emotions_2)

    # 중복된 감정에 해당되는 숫자 모음
    # 감정 → 숫자 리스트로 변환
    reversed_dict_1 = {}

    for num, emotions in emotions_1.items():
        for emotion in emotions:
            reversed_dict_1.setdefault(emotion, []).append(num)

    # # 결과 확인
    # for emotion, nums in reversed_dict_1.items():
    #     print(f"{emotion}: {', '.join(map(str, nums))}")
    #-----------------------------------------------------------------
    # 감정 → 숫자 리스트로 변환
    reversed_dict_2 = {}

    for num, emotions in emotions_2.items():
        for emotion in emotions:
            reversed_dict_2.setdefault(emotion, []).append(num)

    # # 결과 확인
    # for emotion, nums in reversed_dict_2.items():
    #     print(f"{emotion}: {', '.join(map(str, nums))}")

    print(reversed_dict_1)
    print(reversed_dict_2)

    # 감정의 상징 의미 보여주기 
    # 결과 출력
    print("해몽")
    print("-"*10) 
    for emotion, numbers in reversed_dict_1.items():
        for num in numbers:
            row = mind_detail[(mind_detail['감정'] == emotion) & (mind_detail['숫자'] == num)]
            if not row.empty:
                symbol = row.iloc[0]['상징']
                print(f"[{emotion}]  숫자 {num} → {symbol}")

    print("\n오늘의 운세")
    print("-"*10) 
    # 결과 출력
    for emotion, numbers in reversed_dict_2.items():
        for num in numbers:
            row = mind_detail[(mind_detail['감정'] == emotion) & (mind_detail['숫자'] == num)]
            if not row.empty:
                symbol = row.iloc[0]['상징']
                print(f"[{emotion}]  숫자 {num} → {symbol}")
                
    #중복된 숫자 포함 나머지는 랜덤으로 6개 번호 출력
    # 전체 범위 중 중복을 제외한 숫자 후보 만들기
    available_numbers = list(set(range(1, 46)) - set(duplicates))

    # 나머지 숫자 개수만큼 랜덤 선택
    needed_count = 6 - len(duplicates)
    random_numbers = random.sample(available_numbers, needed_count)

    # 최종 번호 만들기
    final_numbers = sorted(duplicates + random_numbers)

    print(final_numbers)

    # 5개의 게임을 출력
    # 중복된 숫자
    duplicates = list(set(selected_number_1) & set(selected_number_2))

    # 중복 제외한 후보 번호
    available_numbers = list(set(range(1, 46)) - set(duplicates))

    # 5회 반복
    all_rounds = []

    for i in range(5):
        needed_count = 6 - len(duplicates)
        random_numbers = random.sample(available_numbers, needed_count)
        final_numbers = sorted(duplicates + random_numbers)
        all_rounds.append(final_numbers)

    # 출력
    for i, numbers in enumerate(all_rounds, start=1):
        print(f"{i}게임: {numbers}")
