import pandas as pd
from collections import Counter
import numpy as np
from scipy.stats import entropy
import matplotlib.pyplot as plt

# CSV 파일 불러오기
df = pd.read_excel("/home/alpaco/project_2/main/best_model/추천번호_5게임.xlsx")  # 파일명을 실제 경로로 교체하세요

# 모든 숫자를 하나의 리스트로 병합
numbers = df.values.flatten()
numbers = numbers[~pd.isnull(numbers)]  # 결측값 제거
numbers = [int(n) for n in numbers]

# 숫자 빈도 계산
count = Counter(numbers)

# 등장 횟수를 확률 분포로 변환
total = sum(count.values())
probs = np.array([v / total for v in count.values()])

# 엔트로피 계산 (base 2)
ent = entropy(probs, base=2)

print("숫자 분포 엔트로피:", ent)

plt.figure(figsize=(12, 5))
plt.bar(count.keys(), count.values())
plt.title("숫자 등장 빈도")
plt.xlabel("숫자")
plt.ylabel("빈도")
plt.grid(True)
plt.show()