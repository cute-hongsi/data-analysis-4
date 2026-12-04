# =====================================================================
#  03단원 따라 치기 - 가이드 K1~K8의 작은 예시를 직접 쳐 보는 손 풀기
# =====================================================================
#
#  확인 문제(03_NumPy_센서데이터와_이상탐지_문제.py)보다 쉬운 연습이에요.
#  가이드에서 본 예시를 내 손으로 치고, 조금씩 끊어서 실행해 봐요.
#
#  사용법
#    1) 가이드(03_NumPy_센서데이터와_이상탐지_가이드.md 미리보기)와 이 파일을 나란히 띄워요.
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
#    - 준비 줄에 np.set_printoptions(precision=2, suppress=True) 가 있어요. 배열이 소수 둘째
#      자리까지만 보여요. 값은 그대로예요 (가이드 "시작하기 전에").
#    - ModuleNotFoundError: No module named 'numpy' 가 나오면
#      Ctrl + Shift + P → Python: Select Interpreter → 경로에 pythoncore-3.15-64 가 있는 것을 골라요.
#      그 파이썬에만 numpy가 있어요. C:\Python315 는 numpy가 없어요.
#    - 파일 전체를 ▶ 버튼으로 실행해도 돼요. 처음 상태에서는 아무것도 안 찍혀요.
# =====================================================================

# ----- 준비 줄: 맨 처음에 이 부분을 골라서 Shift + Enter 하세요 -----
# 이 부분은 준비 코드라 몰라도 돼요. (numpy 불러오기, 화면 설정, K1에서 쓸 data 폴더 위치)
import os
import numpy as np

np.set_printoptions(precision=2, suppress=True)

try:
    DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
except NameError:  # shortcut: Shift+Enter(터미널)로 실행하면 __file__ 이 없어서 이 컴퓨터 경로를 직접 씀, 저장소를 옮기면 고치기
    DATA = "C:/Users/lenovo/Documents/GitHub/data-analysis-4/data"


# ===== K1. 파일을 숫자 표로 읽기 - loadtxt 와 genfromtxt (가이드 K1) =====

# [K1-1] 하려는 일: CSV 글자 줄에서 사이클타임 열(1번 칸)을 숫자로 꺼내요. 01 방식으로 해요.
# 쳐 볼 코드:
#   import csv
#   lines = [
#       "시점,사이클타임,실린더압력",
#       "1,20.7,214.0",
#       "2,20.6,214.0",
#       "3,20.9,218.0",
#   ]
#   r = csv.reader(lines)
#   header = next(r)
#   ct_list = []
#   for row in r:
#       ct_list.append(float(row[1]))
#
#   print(ct_list)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [20.7, 20.6, 20.9]

# [K1-2] 하려는 일: 같은 일을 np.loadtxt 한 줄로 해요. (02 K4 복습)
# 쳐 볼 코드:
#   ct = np.loadtxt(lines, delimiter=",", skiprows=1, usecols=1)
#   print(ct)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [20.7 20.6 20.9]

# [K1-3] 하려는 일: 빈 칸이 있는 글자 줄을 loadtxt 로 읽어 봐요.
# 쳐 볼 코드:
#   gap_lines = [
#       "cycle,vibration",
#       "5,0.509",
#       "6,",
#       "7,0.514",
#   ]
#   print(np.loadtxt(gap_lines, delimiter=",", skiprows=1))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과 (오류가 나는 게 정상이에요. 오류 메시지의 마지막 줄):
#   ValueError: could not convert string '' to float64 at row 1, column 2.
# 💡 row 는 열 이름 줄을 뺀 데이터 줄을 0부터, column 은 칸을 1부터 세요.

# [K1-4] 하려는 일: 같은 줄을 genfromtxt 로 읽어요. 건너뛰기 손잡이 이름이 달라요.
# 쳐 볼 코드:
#   t = np.genfromtxt(gap_lines, delimiter=",", skip_header=1)
#   print(t)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [[5.   0.51]
#    [6.    nan]
#    [7.   0.51]]
# 💡 빈 칸 자리에 nan 이 들어갔어요. loadtxt 는 skiprows, genfromtxt 는 skip_header 예요.

# [K1-5] 하려는 일: 진짜 파일 11_hydraulic_cooler.csv 를 genfromtxt 로 읽고 진동 열을 꺼내요.
# 쳐 볼 코드:
#   COOL = os.path.join(DATA, "11_hydraulic_cooler.csv")
#   cool = np.genfromtxt(COOL, delimiter=",", skip_header=1, encoding="utf-8-sig")
#   print(cool.shape)
#   vib = cool[:, 2]
#   print(vib[:8])
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   (50, 6)
#   [0.52 0.52 0.56 0.52 0.51  nan 0.51 0.52]
# 💡 cycle 6번 줄의 진동이 빈 칸이라 nan 이에요.


# ===== K2. 따로 있는 배열을 표 하나로 묶기 (가이드 K2) =====

# [K2-1] 하려는 일: 사이클타임 3개와 실린더압력 3개를 같은 자리끼리 짝지어 한 줄씩 담아요. 01 방식이에요.
# 쳐 볼 코드:
#   ct_list = [20.7, 20.6, 20.9]
#   cyl_list = [214.0, 214.0, 218.0]
#   rows = []
#   for i in range(3):
#       rows.append([ct_list[i], cyl_list[i]])
#
#   print(rows)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [[20.7, 214.0], [20.6, 214.0], [20.9, 218.0]]

# [K2-2] 하려는 일: 같은 일을 np.column_stack 으로 해요.
# 쳐 볼 코드:
#   ct = np.array(ct_list)
#   cyl = np.array(cyl_list)
#   both = np.column_stack([ct, cyl])
#   print(both)
#   print(both.shape)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [[ 20.7 214. ]
#    [ 20.6 214. ]
#    [ 20.9 218. ]]
#   (3, 2)
# 💡 괄호가 두 겹이에요. 대괄호로 묶은 목록 하나를 넣어요.

# [K2-3] 하려는 일: 같은 두 배열을 위아래로(vstack), 한 줄로(hstack) 붙여서 모양을 비교해요.
# 쳐 볼 코드:
#   print(np.vstack([ct, cyl]).shape)
#   print(np.hstack([ct, cyl]).shape)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   (2, 3)
#   (6,)
# 💡 column_stack (3, 2) 는 줄이 시점, vstack (2, 3) 은 줄이 센서예요.

# [K2-4] 하려는 일: 길이가 다른 배열을 column_stack 해 봐요.
# 쳐 볼 코드:
#   short = np.array([214.0, 214.0])
#   print(np.column_stack([ct, short]))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과 (오류가 나는 게 정상이에요. 오류 메시지의 마지막 줄):
#   ValueError: all the input array dimensions except for the concatenation axis must match exactly, but along dimension 0, the array at index 0 has size 3 and the array at index 1 has size 2
# 💡 뒤쪽 반만 읽어요. "0번째 배열은 3개, 1번째 배열은 2개". hstack 은 이때도 오류가 안 나요.


# ===== K3. axis - 표를 세로로 잴까, 가로로 잴까 (가이드 K3) =====

# [K3-1] 하려는 일: (3, 2) 표에서 칸마다(axis=0), 줄마다(axis=1) 평균을 내요.
# 쳐 볼 코드:
#   both = np.array([[20.7, 214.0],
#                    [20.6, 214.0],
#                    [20.9, 218.0]])
#
#   print(both.mean(axis=0))
#   print(both.mean(axis=1))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [ 20.73 215.33]
#   [117.35 117.3  119.45]
# 💡 axis=0 은 칸 수(2개), axis=1 은 줄 수(3개)만큼 나와요. 117.35 는 센서를 섞어서 뜻이 없어요.

# [K3-2] 하려는 일: 같은 데이터를 vstack 으로 쌓고 axis=0 평균을 내요.
# 쳐 볼 코드:
#   stacked = np.vstack([both[:, 0], both[:, 1]])
#   print(stacked.shape)
#   print(stacked.mean(axis=0))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   (2, 3)
#   [117.35 117.3  119.45]
# 💡 같은 axis=0 인데 뜻 없는 숫자가 나왔어요. vstack 은 줄이 센서라서요. 쌓은 뒤엔 shape 부터 봐요.

# [K3-3] 하려는 일: True/False 표에서 시점(줄)마다, 센서(칸)마다 True 개수를 세요.
# 쳐 볼 코드:
#   hits = np.array([[False, False],
#                    [True,  False],
#                    [True,  True ]])
#
#   print(hits.sum(axis=1))
#   print(hits.sum(axis=0))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [0 1 2]
#   [2 1]
# 💡 True 는 1, False 는 0으로 더해져요.

# [K3-4] 하려는 일: 줄마다 "하나라도 True?"(any), "전부 True?"(all)를 물어요.
# 쳐 볼 코드:
#   print(hits.any(axis=1))
#   print(hits.all(axis=1))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [False  True  True]
#   [False False  True]


# ===== K4. 빈 칸 nan - 찾기 isnan, 피하기 nanmean (가이드 K4) =====

# [K4-1] 하려는 일: nan 이 섞인 리스트의 평균을 01 방식(sum / len)으로 내요.
# 쳐 볼 코드:
#   vals = [0.52, float("nan"), 0.56]
#   print(sum(vals) / len(vals))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   nan
# 💡 nan 이 하나라도 섞이면 더한 값이 nan 이에요.

# [K4-2] 하려는 일: 같은 값을 배열로 만들어 평균·최대·합을 내요.
# 쳐 볼 코드:
#   x = np.array([0.52, np.nan, 0.56])
#   print(x)
#   print(x.mean(), x.max(), x.sum())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [0.52  nan 0.56]
#   nan nan nan
# 💡 함정 ①: 오류 없이 전부 nan 이에요.

# [K4-3] 하려는 일: nan 개수를 == 로 세 보고, np.isnan 으로도 세요.
# 쳐 볼 코드:
#   print((x == np.nan).sum())
#   print(np.isnan(x))
#   print(np.isnan(x).sum())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   0
#   [False  True False]
#   1
# 💡 함정 ②: nan == nan 은 False 라서 == 로는 0개예요. 찾을 때는 np.isnan 이에요.

# [K4-4] 하려는 일: nan 을 건너뛰고 평균을 내고, 몇 개로 나눈 값인지 확인해요.
# 쳐 볼 코드:
#   print(np.nanmean(x))
#   print(np.nansum(x) / 2)
#   print(np.nansum(x) / 3)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   0.54
#   0.54
#   0.36000000000000004
# 💡 nanmean 은 멀쩡한 2개로 나눴어요. 끝의 ...0004 는 소수 계산 오차예요.

# [K4-5] 하려는 일: 0.6 보다 작은 것과 0.6 이상인 것을 세어 더해요.
# 쳐 볼 코드:
#   print((x < 0.6).sum() + (x >= 0.6).sum())
#   print((~np.isnan(x)).sum())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   2
#   2
# 💡 3이 아니에요. nan 은 어느 비교에도 False 라 빠져요. ~ 는 뒤집기, 둘째 줄은 멀쩡한 값 개수예요.


# ===== K5. 조건으로 고르기 - 다른 배열에서 꺼내기, np.where (가이드 K5) =====

# [K5-1] 하려는 일: 기름 온도가 50 넘는 사이클 번호를 01 방식(for + if)으로 모아요.
# 쳐 볼 코드:
#   cycle_list = [45, 46, 47, 48, 49, 50]
#   oil_list = [36.4, 38.9, 57.8, 57.8, 57.8, 57.9]
#   found = []
#   for i in range(len(oil_list)):
#       if oil_list[i] > 50:
#           found.append(cycle_list[i])
#
#   print(found)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [47, 48, 49, 50]

# [K5-2] 하려는 일: 같은 일을 NumPy로 해요. 판정은 oil 로, 꺼내는 건 cycle 에서 해요.
# 쳐 볼 코드:
#   cycle = np.array(cycle_list)
#   oil = np.array(oil_list)
#   big = oil > 50
#   print(big)
#   print(cycle[big])
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [False False  True  True  True  True]
#   [47 48 49 50]
# 💡 길이만 같으면 판정한 배열과 꺼내는 배열이 달라도 돼요.

# [K5-3] 하려는 일: 진동의 빈 칸을 멀쩡한 값들의 평균으로 채워요.
# 쳐 볼 코드:
#   v = np.array([0.50, np.nan, 0.52])
#   filled = np.where(np.isnan(v), np.nanmean(v), v)
#   print(filled)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [0.5  0.51 0.52]
# 💡 np.where(조건, 참이면 넣을 값, 거짓이면 넣을 값) 이에요. for + if/else 를 한 줄로 쓴 거예요.

# [K5-4] 하려는 일: 채우기 전과 후의 표준편차를 비교해요.
# 쳐 볼 코드:
#   print(np.nanstd(v))
#   print(filled.std())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   0.010000000000000009
#   0.008164965809277268
# 💡 평균으로 채우면 표준편차가 줄어요. 채웠으면 채웠다고 적어 둬요.


# ===== K6. 값의 크기 맞추기 - Z-score, 정규화, argmax (가이드 K6) =====

# [K6-1] 하려는 일: "평균에서 2 넘게 떨어지면 이상" 규칙을 진동과 전력에 똑같이 써요.
# 쳐 볼 코드:
#   vib = np.array([0.50, 0.52, 0.51, 0.95])
#   power = np.array([57.0, 54.0, 60.0, 57.0])
#   print((np.abs(vib - vib.mean()) > 2).sum())
#   print((np.abs(power - power.mean()) > 2).sum())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   0
#   2
# 💡 함정 ③: 진짜 튄 진동은 0개, 평범한 전력은 2개예요. 값의 크기가 달라서요.

# [K6-2] 하려는 일: 값 8개를 Z-score 로 바꿔요. (값 - 평균) / 표준편차 예요.
# 쳐 볼 코드:
#   x = np.array([2, 4, 4, 4, 5, 5, 7, 9])
#   print(x.mean(), x.std())
#   z = (x - x.mean()) / x.std()
#   print(z)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   5.0 2.0
#   [-1.5 -0.5 -0.5 -0.5  0.   0.   1.   2. ]
# 💡 9 는 평균 5 에서 4 떨어졌고, 4 ÷ 표준편차 2 = 2 예요. "표준편차 2개만큼 위".

# [K6-3] 하려는 일: |Z| 가 1.5 를 넘는 개수를 세요.
# 쳐 볼 코드:
#   print(np.abs(z))
#   print((np.abs(z) > 1.5).sum())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [1.5 0.5 0.5 0.5 0.  0.  1.  2. ]
#   1
# 💡 1.5 는 "넘는다"가 아니라서 9(Z = 2) 하나만이에요. 실무에서는 3을 많이 써요(3시그마).

# [K6-4] 하려는 일: 가장 큰 값과 그 자리를 찾아요.
# 쳐 볼 코드:
#   print(x.max(), x.argmax())
#   print(x.min(), x.argmin())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   9 7
#   2 0
# 💡 max 는 값, argmax 는 자리예요. 자리를 알면 cycle[자리] 로 사이클 번호를 꺼내요.

# [K6-5] 하려는 일: 정규화(가장 작은 값 0, 가장 큰 값 1)를 해요.
# 쳐 볼 코드:
#   scaled = (x - x.min()) / (x.max() - x.min())
#   print(scaled)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [0.   0.29 0.29 0.29 0.43 0.43 0.71 1.  ]


# ===== K7. 숨은 이상치 찾기 - 빼고 다시 재기, 사분위수 (가이드 K7) =====

# [K7-1] 하려는 일: 13개 값으로 3시그마를 해요. 눈으로는 300 과 3000 이 수상해요.
# 쳐 볼 코드:
#   x = np.array([21, 20, 22, 21, 20, 21, 22, 20, 21, 22, 21, 300, 3000.0])
#   z = np.abs(x - x.mean()) / x.std()
#   print("평균 %.2f / 표준편차 %.2f" % (x.mean(), x.std()))
#   print(x[z > 3])
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   평균 271.62 / 표준편차 791.09
#   [3000.]
# 💡 함정 ④: 3000 이 표준편차를 791 까지 키워서 300 이 안 잡혔어요.

# [K7-2] 하려는 일: 잡힌 3000 을 빼고 평균·표준편차를 다시 재서, 13개 전부를 다시 판정해요.
# 쳐 볼 코드:
#   keep = z <= 3
#   m, s = x[keep].mean(), x[keep].std()
#   print("평균 %.2f / 표준편차 %.2f" % (m, s))
#   z2 = np.abs(x - m) / s
#   print(x[z2 > 3])
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   평균 44.25 / 표준편차 77.11
#   [ 300. 3000.]
# 💡 잴 때만 빼고, 판정은 13개 전부에 해요. 그래서 3000 도 그대로 잡혀요.

# [K7-3] 하려는 일: 사분위수(줄 세운 25%·75% 자리)로 경계를 정해 한 번에 찾아요.
# 쳐 볼 코드:
#   q1, q3 = np.percentile(x, [25, 75])
#   iqr = q3 - q1
#   low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
#   print(q1, q3, iqr, low, high)
#   print(x[(x < low) | (x > high)])
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   21.0 22.0 1.0 19.5 23.5
#   [ 300. 3000.]
# 💡 평균·표준편차를 안 쓰니 3000 에 끌려가지 않아요. 반복 없이 둘 다 찾았어요.


# ===== K8. 흐름과 급변 - 차분 np.diff, 이동평균 np.convolve (가이드 K8) =====

# [K8-1] 하려는 일: 바로 앞 값과의 차이를 01 방식(for)으로 구해요.
# 쳐 볼 코드:
#   oil_list = [35.0, 35.0, 36.0, 58.0, 58.0]
#   gaps = []
#   for i in range(len(oil_list) - 1):
#       gaps.append(oil_list[i + 1] - oil_list[i])
#
#   print(gaps)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [0.0, 1.0, 22.0, 0.0]

# [K8-2] 하려는 일: 같은 일을 np.diff 로 하고, 가장 크게 오른 곳이 "시점 몇 -> 몇"인지 찾아요.
# 쳐 볼 코드:
#   oil = np.array(oil_list)
#   gap = np.diff(oil)
#   print(gap, gap.size)
#   cycle = np.array([1, 2, 3, 4, 5])
#   i = gap.argmax()
#   print(cycle[i], "->", cycle[i + 1])
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [ 0.  1. 22.  0.] 4
#   3 -> 4
# 💡 5개 사이의 차이는 4개예요. gap[2] 는 oil[3] - oil[2] 라서 "시점 3 -> 4" 예요.

# [K8-3] 하려는 일: 3개씩 묶은 이동평균을 np.convolve 로 구해요.
# 쳐 볼 코드:
#   ma = np.convolve(oil, np.ones(3) / 3, mode="valid")
#   print(ma, ma.size)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [35.33 43.   50.67] 3
# 💡 함정 ⑤: 36 -> 58 한 번에 뛴 게 35.33 -> 43 -> 50.67 로 완만해졌어요. 개수도 5 - 3 + 1 = 3 개예요.


# =====================================================================
# 다 쳤으면 확인 문제(03_NumPy_센서데이터와_이상탐지_문제.py)로 가세요.
# =====================================================================
