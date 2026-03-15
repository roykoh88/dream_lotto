import matplotlib.pyplot as plt
import pandas as pd

# 등장 횟수 데이터 (예시)
number_counts = {
    1: 18, 2: 14, 3: 8, 4: 17, 5: 15, 6: 13, 7: 12, 8: 9, 9: 14, 10: 9,
    11: 14, 12: 54, 13: 10, 14: 20, 15: 18, 16: 17, 17: 18, 18: 18, 19: 12, 20: 11,
    21: 22, 22: 25, 23: 11, 24: 15, 25: 22, 26: 22, 27: 13, 28: 8, 29: 13, 30: 11,
    31: 22, 32: 25, 33: 26, 34: 10, 35: 7, 36: 14, 37: 17, 38: 13, 39: 18, 40: 17,
    41: 12, 42: 10, 43: 13, 44: 14, 45: 19
}

# pandas DataFrame으로 변환
df = pd.DataFrame(list(number_counts.items()), columns=["번호", "등장횟수"])
df.sort_values("번호", inplace=True)

# 시각화
plt.figure(figsize=(16, 6))
bars = plt.bar(df["번호"], df["등장횟수"], color='skyblue', edgecolor='black')

# 가장 많이 나온 숫자 강조
max_count = df["등장횟수"].max()
for bar in bars:
    if bar.get_height() == max_count:
        bar.set_color('orange')
        bar.set_edgecolor('red')

# 레이블 추가
plt.title("숫자별 등장 횟수", fontsize=16)
plt.xlabel("번호", fontsize=12)
plt.ylabel("등장 횟수", fontsize=12)
plt.xticks(range(1, 46))
plt.grid(axis='y', linestyle='--', alpha=0.5)

# 값 라벨 추가
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2.0, height + 0.5, f'{int(height)}', ha='center', va='bottom', fontsize=9)

plt.tight_layout()
plt.show()