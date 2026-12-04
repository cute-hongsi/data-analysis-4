# =====================================================================
#  08단원 따라 치기 - 가이드 K1~K7의 작은 예시를 직접 쳐 보는 손 풀기
# =====================================================================
#
#  확인 문제(08_이상치와_중복데이터_문제.py)보다 쉬운 연습이에요.
#  가이드에서 본 예시를 내 손으로 치고, 조금씩 끊어서 실행해 봐요.
#
#  사용법
#    1) 가이드(08_이상치와_중복데이터_가이드.md 미리보기)와 이 파일을 나란히 띄워요.
#    2) 단계마다 "쳐 볼 코드"를 보고, 그 아래 빈자리에 직접 타이핑해요. 복사하지 말고요.
#    3) 친 줄을 마우스로 골라서 Shift + Enter 를 눌러요. 아래 터미널에서 실행돼요.
#    4) 터미널에 나온 결과를 "기대 결과"와 비교해요. 똑같으면 맞게 친 거예요.
#
#  알아 둘 것
#    - 터미널은 앞에서 실행한 변수를 기억해요. 그래서 처음에는 아래 "준비 줄"부터
#      골라서 실행하고, 같은 K 안에서는 위 단계부터 순서대로 실행해요.
#    - K마다 첫 단계에서 필요한 값을 새로 만들어요. 그래서 K 하나만 골라서 해도 돼요.
#      (준비 줄은 언제나 먼저 실행해요.)
#    - for, if 처럼 들여 쓴 묶음은 for 줄부터 묶음의 마지막 줄까지 한꺼번에 골라서 실행해요.
#      묶음이 끝나면 빈 줄을 하나 두고 다음 줄(print 등)을 써요. 터미널은 빈 줄을 보고 묶음이 끝난 걸 알아요.
#      그래도 SyntaxError 가 나면, 묶음과 그다음 줄을 따로 골라 실행해요.
#    - 표의 칸이 삐뚤게 보이는 건 한글이 화면에서 2칸 폭이라서예요. 코드가 틀린 게 아니에요.
#    - ModuleNotFoundError: No module named 'pandas' 가 나오면
#      Ctrl + Shift + P → Python: Select Interpreter → 경로에 pythoncore-3.15-64 가 있는 것을 골라요.
#      그 파이썬에만 pandas 와 numpy 가 있어요. C:\Python315 는 없어요.
#    - 파일 전체를 ▶ 버튼으로 실행해도 돼요. 처음 상태에서는 아무것도 안 찍혀요.
# =====================================================================

# ----- 준비 줄: 맨 처음에 이 부분을 골라서 Shift + Enter 하세요 -----
# 이 부분은 준비 코드라 몰라도 돼요. (pandas·numpy 불러오기, 진짜 파일을 읽을 data 폴더 위치)
import os
import numpy as np
import pandas as pd

try:
    DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
except NameError:  # shortcut: Shift+Enter(터미널)로 실행하면 __file__ 이 없어서 이 컴퓨터 경로를 직접 씀, 저장소를 옮기면 고치기
    DATA = "C:/Users/lenovo/Documents/GitHub/data-analysis-4/data"


# ===== K1. 사분위수 - 줄 세워서 네 토막 quantile (가이드 K1) =====

# [K1-1] 하려는 일: 기록 8개를 줄 세우고, 25% 자리 번호를 계산해요. 01 방식이에요.
# 쳐 볼 코드:
#   xs = [18, 19, 20, 20, 21, 22, 24, 95]
#   s_list = sorted(xs)
#   pos = (len(s_list) - 1) * 0.25
#   print(pos)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   1.75
# 💡 1번 자리와 2번 자리 "사이"예요 (0부터 세요).

# [K1-2] 하려는 일: 두 자리 값 사이를 비율로 나눠서(보간) Q1 을 손으로 구해요.
# 쳐 볼 코드:
#   left = s_list[int(pos)]
#   right = s_list[int(pos) + 1]
#   frac = pos - int(pos)
#   q1 = left + frac * (right - left)
#   print(left, right, frac, q1)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   19 20 0.75 19.75
# 💡 19.75 는 데이터에 없는 숫자예요. 사분위수는 "자리"로 계산해서 그래요.

# [K1-3] 하려는 일: 같은 값을 NumPy(03 방식)와 pandas 로 구해요.
# 쳐 볼 코드:
#   print(np.percentile(xs, 25))
#   s = pd.Series(xs)
#   print(s.quantile(0.25))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   19.75
#   19.75
# 💡 percentile 은 퍼센트(25), quantile 은 비율(0.25)로 적어요.

# [K1-4] 하려는 일: Q1·Q2·Q3 을 한 번에 구하고, 중앙값과 비교해요.
# 쳐 볼 코드:
#   print(s.quantile([0.25, 0.5, 0.75]).tolist())
#   print(s.median())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [19.75, 20.5, 22.5]
#   20.5

# [K1-5] 하려는 일: 맨 끝 값 95 를 9500 으로 바꾸면 사분위수와 평균이 어떻게 되는지 봐요.
# 쳐 볼 코드:
#   s2 = pd.Series([18, 19, 20, 20, 21, 22, 24, 9500])
#   print(s2.quantile([0.25, 0.5, 0.75]).tolist())
#   print(s.mean(), s2.mean())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [19.75, 20.5, 22.5]
#   29.875 1205.5
# 💡 사분위수는 그대로, 평균만 크게 움직였어요 (로버스트).

# [K1-6] 하려는 일: 빈 칸이 섞인 값으로 중앙값을 구하고, 몇 개로 계산했는지 세요.
# 쳐 볼 코드:
#   s_gap = pd.Series([20.0, None, 22.0, 21.0])
#   print(s_gap.quantile(0.5))
#   print(len(s_gap), s_gap.count())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   21.0
#   4 3
# 💡 함정 ①: pandas 는 빈 칸을 조용히 빼요. 4줄인데 3개로 계산했어요. count() 로 확인해요.


# ===== K2. IQR 과 경계 두 개 - 경계 밖을 True/False 로 (가이드 K2) =====

# [K2-1] 하려는 일: Q1, Q3, IQR, 경계 두 개를 구해요.
# 쳐 볼 코드:
#   s = pd.Series([18, 19, 20, 20, 21, 22, 24, 95])
#   q1 = s.quantile(0.25)
#   q3 = s.quantile(0.75)
#   iqr = q3 - q1
#   low = q1 - 1.5 * iqr
#   high = q3 + 1.5 * iqr
#   print(q1, q3, iqr)
#   print(low, high)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   19.75 22.5 2.75
#   15.625 26.625

# [K2-2] 하려는 일: 값마다 "경계 밖인가?"를 01 방식(for + if + or)으로 표시해요.
# 쳐 볼 코드:
#   far_list = []
#   for v in [18, 19, 20, 20, 21, 22, 24, 95]:
#       if v < low or v > high:
#           far_list.append(True)
#       else:
#           far_list.append(False)
#
#   print(far_list)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [False, False, False, False, False, False, False, True]

# [K2-3] 하려는 일: 같은 일을 pandas 로 해요. 참거짓 열을 만들고 개수를 세요.
# 쳐 볼 코드:
#   far = (s < low) | (s > high)
#   print(far.tolist())
#   print(far.sum())
#   print(s[far].tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [False, False, False, False, False, False, False, True]
#   1
#   [95]
# 💡 or 대신 | 를 쓰고, 비교마다 괄호를 쳐요.

# [K2-4] 하려는 일: 괄호를 빼먹으면 어떻게 되는지 봐요.
# 쳐 볼 코드:
#   print(s < low | s > high)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과 (오류가 나는 게 정상이에요. 오류 메시지의 마지막 줄):
#   TypeError: Cannot perform 'ror_' with a dtyped [int64] array and scalar of type [bool]
# 💡 | 를 < 보다 먼저 계산해서 생긴 오류예요. (s < low) | (s > high) 로 고쳐요.

# [K2-5] 하려는 일: 빈 칸은 비교에서 어떻게 되는지 봐요.
# 쳐 볼 코드:
#   sn = pd.Series([20.0, None, 95.0])
#   print((sn > 26.625).tolist())
#   print((sn <= 26.625).tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [False, False, True]
#   [True, False, False]
# 💡 빈 칸은 > 로도 <= 로도 False 예요. 경계 밖도, 경계 안도 아니에요.

# [K2-6] 하려는 일: 진짜 사이클타임으로 경계를 구하고, 먼저 반올림하면 어떻게 되는지 비교해요.
# 쳐 볼 코드:
#   cast = pd.read_csv(os.path.join(DATA, "16_diecasting.csv"), encoding="utf-8-sig")
#   cycle = cast["사이클타임"]
#   cq1 = cycle.quantile(0.25)
#   cq3 = cycle.quantile(0.75)
#   print(cq3 + 1.5 * (cq3 - cq1))
#   print(round(cq3, 2) + 1.5 * (round(cq3, 2) - round(cq1, 2)))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   58.61249999999999
#   58.6
# 💡 함정 ②: 계산은 원래 숫자로, 반올림은 보여 줄 때만. 끝의 ...999 는 소수 저장 오차예요.


# ===== K3. 참거짓 열로 줄 고르기 - loc, ~, & (가이드 K3) =====

# [K3-1] 하려는 일: 사이클타임이 30 넘는 줄의 샷 번호를 01 방식으로 찍어요.
# 쳐 볼 코드:
#   shots = [1, 2, 3, 4, 5]
#   times = [20.0, 21.0, 95.0, 22.0, 60.0]
#   for i in range(len(times)):
#       if times[i] > 30:
#           print(shots[i], times[i])
#
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   3 95.0
#   5 60.0

# [K3-2] 하려는 일: 같은 일을 표와 loc 로 해요. 샷·상태 열만 보여요.
# 쳐 볼 코드:
#   df = pd.DataFrame({"샷": shots, "사이클타임": times, "상태": [0, 0, 1, 0, 0]})
#   far = df["사이클타임"] > 30
#   print(df.loc[far, ["샷", "상태"]].to_string(index=False))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#    샷  상태
#    3   1
#    5   0

# [K3-3] 하려는 일: ~ 로 뒤집고, & 로 "경계 밖이면서 정상"인 줄을 골라요.
# 쳐 볼 코드:
#   print(df.loc[~far, "샷"].tolist())
#   print(df.loc[far & (df["상태"] == 0), "샷"].tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [1, 2, 4]
#   [5]

# [K3-4] 하려는 일: 빈 칸이 있을 때 ~far 에 무엇이 들어가는지 봐요.
# 쳐 볼 코드:
#   df2 = pd.DataFrame({"샷": [1, 2, 3], "사이클타임": [20.0, None, 95.0]})
#   far2 = df2["사이클타임"] > 30
#   print(df2.loc[~far2])
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#      샷  사이클타임
#   0  1   20.0
#   1  2    NaN
# 💡 ~far 는 "경계 안"이 아니라 "경계 밖이 아닌 줄"이에요. 빈 칸 줄도 들어가요.


# ===== K4. 세 칸으로 나누고 교차표 - 덧칠과 pd.crosstab (가이드 K4) =====

# [K4-1] 하려는 일: 줄마다 "경계 안 / 미측정 / 경계 밖" 이름표를 01 방식으로 붙여요.
# 쳐 볼 코드:
#   times = [20.0, 21.0, 95.0, None, 60.0, 22.0]
#   labels = [0, 1, 1, 1, 0, 0]
#   zone_list = []
#   for t in times:
#       if t is None:
#           zone_list.append("미측정")
#       elif t > 30:
#           zone_list.append("경계 밖")
#       else:
#           zone_list.append("경계 안")
#
#   print(zone_list)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   ['경계 안', '경계 안', '경계 밖', '미측정', '경계 밖', '경계 안']

# [K4-2] 하려는 일: 같은 일을 pandas 로 해요. 전부 "경계 안"으로 칠하고 두 번 덧칠해요.
# 쳐 볼 코드:
#   df = pd.DataFrame({"사이클타임": times, "상태": labels})
#   far = df["사이클타임"] > 30
#   zone = pd.Series("경계 안", index=df.index, name="분류")
#   zone[df["사이클타임"].isna()] = "미측정"
#   zone[far] = "경계 밖"
#   print(zone.tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   ['경계 안', '경계 안', '경계 밖', '미측정', '경계 밖', '경계 안']

# [K4-3] 하려는 일: 이름표와 상태를 겹쳐 세요.
# 쳐 볼 코드:
#   print(pd.crosstab(zone, df["상태"]))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   상태    0  1
#   분류
#   경계 밖  1  1
#   경계 안  2  1
#   미측정   0  1

# [K4-4] 하려는 일: "미측정"을 떼지 않으면 교차표가 어떻게 되는지 봐요.
# 쳐 볼 코드:
#   zone2 = pd.Series("경계 안", index=df.index, name="분류")
#   zone2[far] = "경계 밖"
#   print(pd.crosstab(zone2, df["상태"]))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   상태    0  1
#   분류
#   경계 밖  1  1
#   경계 안  2  2
# 💡 함정 ③: 빈 칸 줄이 "경계 안 + 상태 1"로 섞였어요. 측정값이 없으면 정상인지 몰라요.


# ===== K5. Z-score 와 비교 (가이드 K5) =====

# [K5-1] 하려는 일: 값 하나가 크게 튀면 평균과 중앙값이 어떻게 되는지 봐요.
# 쳐 볼 코드:
#   a = pd.Series([20, 21, 22, 23, 24])
#   b = pd.Series([20, 21, 22, 23, 6170])
#   print(a.mean(), a.median())
#   print(b.mean(), b.median())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   22.0 22.0
#   1251.2 22.0

# [K5-2] 하려는 일: 03 K7 의 13개 값으로 Z-score 를 pandas 로 구하고 |Z| > 3 을 골라요.
# 쳐 볼 코드:
#   x = [21, 20, 22, 21, 20, 21, 22, 20, 21, 22, 21, 300, 3000.0]
#   s = pd.Series(x)
#   z = (s - s.mean()) / s.std()
#   print(z.round(2).tolist())
#   print(s[z.abs() > 3].tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [-0.3, -0.31, -0.3, -0.3, -0.31, -0.3, -0.3, -0.31, -0.3, -0.3, -0.3, 0.03, 3.31]
#   [3000.0]
# 💡 함정 ④: 3000 이 평균과 표준편차를 키워서 300 의 Z 가 0.03 이에요.

# [K5-3] 하려는 일: NumPy 표준편차와 pandas 표준편차를 비교해요.
# 쳐 볼 코드:
#   print(round(np.array(x).std(), 2), round(s.std(), 2))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   791.09 823.4
# 💡 NumPy 는 N 으로, pandas 는 N-1 로 나누는 게 기본이에요 (04 K6).

# [K5-4] 하려는 일: 같은 값을 IQR 로 재요.
# 쳐 볼 코드:
#   q1 = s.quantile(0.25)
#   q3 = s.quantile(0.75)
#   iqr = q3 - q1
#   far = (s < q1 - 1.5 * iqr) | (s > q3 + 1.5 * iqr)
#   print(s[far].tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [300.0, 3000.0]

# [K5-5] 하려는 일: 잡힌 3000 을 빼고 Z 를 다시 재요.
# 쳐 볼 코드:
#   after = s[z.abs() <= 3]
#   z_after = (after - after.mean()) / after.std()
#   print(after[z_after.abs() > 3].tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [300.0]


# ===== K6. 처리 네 가지 - 표시만 / 지우기 / clip / mask (가이드 K6) =====

# [K6-1] 하려는 일: = 로만 받은 표에 열을 붙이면 원본이 어떻게 되는지 봐요.
# 쳐 볼 코드:
#   df = pd.DataFrame({"사이클타임": [20.0, 95.0]})
#   same = df
#   same["표시"] = "확인"
#   print(df.columns.tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   ['사이클타임', '표시']
# 💡 함정 ⑥: same 은 사본이 아니라 같은 표에 붙인 다른 이름이에요. 원본에도 열이 붙었어요.

# [K6-2] 하려는 일: .copy() 로 사본을 만들어 열을 붙여요.
# 쳐 볼 코드:
#   df2 = pd.DataFrame({"사이클타임": [20.0, 95.0]})
#   marked = df2.copy()
#   marked["표시"] = "확인"
#   print(df2.columns.tolist())
#   print(marked.columns.tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   ['사이클타임']
#   ['사이클타임', '표시']

# [K6-3] 하려는 일: 경계(15~30) 밖 줄을 지우고, 상태 1 이 몇 줄 남는지 세요.
# 쳐 볼 코드:
#   t = pd.DataFrame({
#       "사이클타임": [20.0, 21.0, None, 22.0, 95.0],
#       "상태": [0, 0, 0, 1, 1],
#   })
#   far = (t["사이클타임"] < 15.0) | (t["사이클타임"] > 30.0)
#   kept = t.loc[~far]
#   print(len(t), len(kept))
#   print((t["상태"] == 1).sum(), (kept["상태"] == 1).sum())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   5 4
#   2 1
# 💡 지우면 그 줄의 라벨(상태 1)도 같이 사라져요.

# [K6-4] 하려는 일: clip 과 mask 를 나란히 해 봐요.
# 쳐 볼 코드:
#   s = t["사이클타임"]
#   print(s.clip(lower=15.0, upper=30.0).tolist())
#   print(s.mask(far).tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [20.0, 21.0, nan, 22.0, 30.0]
#   [20.0, 21.0, nan, 22.0, nan]
# 💡 clip 은 경계값으로, mask 는 빈 칸으로 바꿔요. 둘 다 줄 수는 그대로예요.

# [K6-5] 하려는 일: clip 으로 바뀐 칸 수를 != 로 세고, 빈 칸을 빼고도 세요.
# 쳐 볼 코드:
#   squeezed = s.clip(lower=15.0, upper=30.0)
#   print((s != squeezed).sum())
#   changed = (s != squeezed) & s.notna()
#   print(changed.sum())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   2
#   1
# 💡 함정 ⑤: NaN != NaN 은 True 라서 안 바뀐 빈 칸까지 세어져요. & s.notna() 를 붙여요.


# ===== K7. 중복 - duplicated, drop_duplicates, subset, keep (가이드 K7) =====

# [K7-1] 하려는 일: "이 줄, 아까 나왔나?"를 01 방식으로 표시해요.
# 쳐 볼 코드:
#   rows = [(1, 20.5, 0), (2, 21.0, 0), (1, 20.5, 0), (3, 22.0, 0)]
#   seen = []
#   dup_list = []
#   for r in rows:
#       if r in seen:
#           dup_list.append(True)
#       else:
#           dup_list.append(False)
#           seen.append(r)
#
#   print(dup_list)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [False, False, True, False]

# [K7-2] 하려는 일: 표로 만들어 duplicated() 와 keep=False 를 비교해요.
# 쳐 볼 코드:
#   df = pd.DataFrame({
#       "샷": [1, 2, 1, 3, 4],
#       "기록": [20.5, 21.0, 20.5, None, None],
#       "상태": [0, 0, 0, 0, 1],
#   })
#   print(df.duplicated().tolist())
#   print(df.duplicated(keep=False).tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [False, False, True, False, False]
#   [True, False, True, False, False]
# 💡 기본은 두 번째부터 True, keep=False 는 짝을 모두 True 로 해요.

# [K7-3] 하려는 일: 중복 줄을 지우고 표 크기를 비교해요.
# 쳐 볼 코드:
#   clean = df.drop_duplicates()
#   print(df.shape, "->", clean.shape)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   (5, 3) -> (4, 3)

# [K7-4] 하려는 일: subset 을 기록 열로 바꿔 봐요.
# 쳐 볼 코드:
#   print(df.duplicated(subset=["기록"]).tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [False, False, True, False, True]
# 💡 함정 ⑦: duplicated 는 NaN 과 NaN 을 "같다"고 봐요. 샷 3 과 샷 4 가 같은 줄로 묶였어요.

# [K7-5] 하려는 일: keep 만 바꿔서 남은 줄을 비교해요.
# 쳐 볼 코드:
#   first = df.drop_duplicates(subset=["기록"], keep="first")
#   last = df.drop_duplicates(subset=["기록"], keep="last")
#   print(first["샷"].tolist(), first["상태"].tolist())
#   print(last["샷"].tolist(), last["상태"].tolist())
#   print(first.shape, last.shape, first.equals(last))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [1, 2, 3] [0, 0, 0]
#   [2, 1, 4] [0, 0, 1]
#   (3, 3) (3, 3) False
# 💡 크기는 같은데 다른 표예요. 상태 1 이 남느냐가 keep 에 달렸어요. keep 은 늘 적어 둬요.


# =====================================================================
# 다 쳤으면 확인 문제(08_이상치와_중복데이터_문제.py)로 가세요.
# =====================================================================
