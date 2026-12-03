# =====================================================================
#  11단원 확인 문제 - 정답
# =====================================================================
#  먼저 11_종합실습_문제.py 를 스스로 풀어 본 다음에 여세요.
#  이 파일을 실행하면 모든 문제의 정답 결과가 찍혀요:
#      py 데이터분석_실습/11_종합실습_정답.py
# =====================================================================

import os

import numpy as np
import pandas as pd

# 이 파일이 어디서 실행되든 한 칸 위의 data 폴더를 찾아요
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")

heat_raw = pd.read_csv(os.path.join(DATA, "19_열처리_공정.csv"), encoding="utf-8-sig")
ai4i = pd.read_csv(os.path.join(DATA, "19_ai4i_샘플.csv"), encoding="utf-8-sig")


# ---------------------------------------------------------------------
# 문제 1. 결과 예측하기
# ---------------------------------------------------------------------
print("[문제 1]")
s = pd.Series([3.0, 8.0, 1.0, 9.0, 5.0])
print((s > 4).tolist())
print(int((s > 4).sum()), float((s > 4).mean()))
print(int(((s < 2) | (s > 8)).sum()))
# 해설
#   s > 4              값마다 "4보다 큰가?" 를 물어서 참거짓 5개를 돌려줘요 (가이드 K2)
#   .sum()             참은 1, 거짓은 0 으로 더해요 -> 참의 개수 3
#   .mean()            3 / 5 = 0.6 -> 참의 "비율" 이에요
#   (s < 2) | (s > 8)  "2보다 작거나 8보다 크다" -> 1.0 과 9.0 두 개
#                      | 양쪽 조건에 괄호가 꼭 있어야 해요


# ---------------------------------------------------------------------
# 문제 2. 처음 보는 표 살펴보기
# ---------------------------------------------------------------------
print("[문제 2]")
print("크기:", heat_raw.shape)
col = heat_raw["sensor_10"]
print("sensor_10 자료형:", col.dtype)
print("sensor_10 빈 칸:", int(col.isna().sum()), "개")
print("sensor_10 최소:", col.min(), "/ 최대:", col.max())
# 해설: shape 는 (줄 수, 열 수) 예요. 숫자 열이라 dtype 이 float64 로 나와요.
#       min()·max() 는 빈 칸(NaN)을 알아서 빼고 재요. 그래서 빈 칸 개수를 따로 세어 둬야 해요.


# ---------------------------------------------------------------------
# 문제 3. 똑같은 줄 찾아 지우기
# ---------------------------------------------------------------------
print("[문제 3]")
twin_rows = heat_raw.index[heat_raw.duplicated(keep=False)].tolist()
print("겹치는 줄 번호:", twin_rows)
heat = heat_raw.drop_duplicates().reset_index(drop=True)
print("지운 뒤 크기:", heat.shape, "/ 마지막 줄 번호:", heat.index[-1])
print("검산:", len(heat_raw), "-", int(heat_raw.duplicated().sum()), "=", len(heat))
# 해설
#   duplicated()            "위에 똑같은 줄이 이미 있었나?" -> 두 번째 등장(300, 301)만 참
#   duplicated(keep=False)  첫 등장(10, 20)까지 같이 참으로 표시해요. 짝을 눈으로 볼 때 써요
#   reset_index(drop=True)  번호를 0~299 로 다시 매겨요. 안 하면 마지막 번호가 301 로 남아요


# ---------------------------------------------------------------------
# 문제 4. 빈 칸 세기와 채우기
# ---------------------------------------------------------------------
print("[문제 4]")
sensors = []
for c in heat.columns:
    if c.startswith("sensor_"):    # 이름이 sensor_ 로 시작하는 열만
        sensors.append(c)
# ↑ 위 코드를 한 줄로 줄이면 (실습 파일에서는 이렇게 써요):
# sensors = [c for c in heat.columns if c.startswith("sensor_")]
# [한 줄로 바꾸는 순서]
#   ① .append( ) 괄호 안에 있던 것을 맨 앞에   → c
#   ② for 줄을 콜론(:) 빼고 그 뒤에           → for c in heat.columns
#   ③ if 줄을 콜론(:) 빼고 맨 뒤에            → if c.startswith("sensor_")
#   ④ 전체를 대괄호 [ ] 로 감싸요             → [c for c in heat.columns if c.startswith("sensor_")]
#   빈 리스트를 만드는 줄(sensors = [])과 .append( ) 는 [ ] 가 대신 해 줘요.
row_na = heat[sensors].isna().sum(axis=1)
print("빈 칸이 3개 이상인 줄:", int((row_na >= 3).sum()), "줄")
s10_empty = heat["sensor_10"].isna()
print("sensor_10 이 빈 줄:", int(s10_empty.sum()), "줄 / 그중 판정 1:", int((s10_empty & (heat["판정"] == 1)).sum()), "줄")
filled = heat.copy()
med = filled["sensor_10"].median()
filled["sensor_10"] = filled["sensor_10"].fillna(med)
print("채운 값(중앙값):", med)
print("빈 칸 - 원본 heat:", int(heat["sensor_10"].isna().sum()), "/ 채운 표:", int(filled["sensor_10"].isna().sum()))
# 해설
#   sum(axis=1) 은 "줄마다" 세요. 결과 길이가 300 이면 줄별, 20 이면 열별이에요 (가이드 K4)
#   s10_empty & (판정 == 1) 은 "둘 다 참" 인 줄이에요. 빈 칸 30줄 중 판정 1 은 0줄이에요.
#   (빈 칸이 이상 줄에 몰려 있지는 않다는 뜻이에요. 그래도 "왜 비었나" 는 이것만으로 몰라요)
#   .copy() 로 새 표를 만들었기 때문에 원본 heat 의 빈 칸 30개는 그대로 남아요.
#   filled = heat 처럼 쓰면 같은 표에 이름만 둘이 돼서 원본까지 채워져요.


# ---------------------------------------------------------------------
# 문제 5. 이상치를 IQR 로 재기 - 원본 vs 채운 뒤
# ---------------------------------------------------------------------
print("[문제 5]")
v = heat["sensor_10"]
q1 = v.quantile(0.25)
q3 = v.quantile(0.75)
iqr = q3 - q1
low = q1 - 1.5 * iqr
high = q3 + 1.5 * iqr
out_raw = (v < low) | (v > high)
print("울타리:", round(low, 2), "~", round(high, 2))
print("원본 이상치:", int(out_raw.sum()), "개 / 그중 판정 1:", int((out_raw & (heat["판정"] == 1)).sum()), "개")

v_filled = v.fillna(v.median())
f_q1 = v_filled.quantile(0.25)
f_q3 = v_filled.quantile(0.75)
f_iqr = f_q3 - f_q1
out_filled = (v_filled < f_q1 - 1.5 * f_iqr) | (v_filled > f_q3 + 1.5 * f_iqr)
print("IQR - 원본:", round(iqr, 3), "/ 채운 뒤:", round(f_iqr, 3))
print("채운 뒤 이상치:", int(out_filled.sum()), "개 (원본보다", int(out_filled.sum()) - int(out_raw.sum()), "개 늘어남)")
# 해설
#   빈 칸은 비교하면 늘 거짓이라 이상치로 안 잡혀요. 그래서 원본 그대로 재도 돼요.
#   중앙값으로 30칸을 채우면 가운데에 같은 값이 쌓여서 IQR 이 좁아지고, 울타리도 좁아져요.
#   그러면 멀쩡하던 값이 울타리 밖으로 밀려나요. 이상치는 "채우기 전에" 재요 (가이드 K5).


# ---------------------------------------------------------------------
# 문제 6. 구간으로 묶어 고장률 보기
# ---------------------------------------------------------------------
print("[문제 6]")
ai4i["마모구간"] = pd.cut(
    ai4i["공구마모_min"],
    bins=[-1, 49, 99, 149, 199, 249],
    labels=["0~49", "50~99", "100~149", "150~199", "200~249"],
)
by_wear = ai4i.groupby("마모구간", observed=True).agg(
    줄수=("고장여부", "size"),
    고장=("고장여부", "sum"),
)
by_wear["고장률%"] = (by_wear["고장"] / by_wear["줄수"] * 100).round(1)
print(by_wear.reset_index().to_string(index=False))
print("검산: 줄수 합", int(by_wear["줄수"].sum()), "/ 고장 합", int(by_wear["고장"].sum()))
# 해설
#   pd.cut 은 "초과 ~ 이하" 로 잘라요. 0분을 넣으려고 왼쪽 끝을 -1 로 뒀어요.
#   "고장" 은 0/1 열의 합이라 고장 건수예요. 건수끼리 비교하지 말고 줄수로 나눈 비율로 봐요.
#   150분부터 고장률이 껑충 뛰고(1.7% -> 11.2%), 200분 이상이 14.0% 로 가장 높아요.
#   그래서 문제 7 에서 "200분 이상이면 고장" 이라는 규칙을 세워 봐요.


# ---------------------------------------------------------------------
# 문제 7. 규칙 하나를 만들고 채점하기
# ---------------------------------------------------------------------
print("[문제 7]")
truth = ai4i["고장여부"] == 1
rule = ai4i["공구마모_min"] >= 200
hit = int((rule & truth).sum())
miss = int((~rule & truth).sum())
false_alarm = int((rule & ~truth).sum())
n_picked = int(rule.sum())
print("고른 줄:", n_picked, "/ 맞춤:", hit, "/ 놓침:", miss, "/ 헛맞춤:", false_alarm)
print("정밀도:", round(hit / n_picked * 100, 1), "% / 재현율:", round(hit / int(truth.sum()) * 100, 1), "%")
print("정확도 - 이 규칙:", round(float((rule == truth).mean()) * 100, 1), "% / '전부 정상':", round(float((~truth).mean()) * 100, 1), "%")
# 해설
#   맞춤   = 골랐고(rule) 진짜 고장(truth)     -> rule & truth
#   놓침   = 안 골랐는데(~rule) 진짜 고장       -> ~rule & truth
#   헛맞춤 = 골랐는데 실제로는 정상(~truth)     -> rule & ~truth
#   정확도만 보면 '전부 정상'(94.0%)이 이 규칙보다 높아요. 그런데 '전부 정상' 은 고장을 0건 잡아요.
#   이 규칙은 고장 절반 가까이를 잡아요. 그래서 불균형 데이터는 정확도 말고 맞춤·놓침·헛맞춤으로 채점해요.


# ---------------------------------------------------------------------
# 문제 8. 그 성적이 우연보다 나은가 (도전)
# ---------------------------------------------------------------------
print("[문제 8]")
rng = np.random.default_rng(0)
hits_by_chance = []
for i in range(500):
    shuffled = pd.Series(rng.permutation(truth.values), index=ai4i.index)
    hits_by_chance.append(int((rule & shuffled).sum()))
hits_by_chance = np.array(hits_by_chance)
print("실제 맞춤:", hit)
print("섞어서 500번 - 평균 맞춤:", round(float(hits_by_chance.mean()), 2), "/ 가장 많이:", int(hits_by_chance.max()))
print("실제 맞춤 이상 나온 회차:", int((hits_by_chance >= hit).sum()), "/ 500")
# 해설
#   permutation 은 고장 48개와 정상 752개를 그대로 두고 "자리만" 섞어요.
#   그러면 규칙과 고장 사이의 관계가 사라져요. 그때도 규칙은 우연히 몇 건은 맞혀요.
#   그 "우연의 맞춤" 이 기준선이에요. 실제 맞춤이 500번 중 한 번도 안 나온 크기라면
#   "우연이라고 보기 어렵다" 고 말할 수 있어요. 그래도 "고장을 예측한다" 는 아니에요.
#   절반 넘게 놓치고, 헛맞춤도 많기 때문이에요.
