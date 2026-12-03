# =====================================================================
#  03단원 확인 문제 - 정답
# =====================================================================
#  먼저 03_NumPy_센서데이터와_이상탐지_문제.py 를 스스로 풀어 본 다음에 여세요.
#  이 파일을 실행하면 모든 문제의 정답 결과가 찍혀요:
#      py 데이터분석_실습/03_NumPy_센서데이터와_이상탐지_정답.py
# =====================================================================

import os

import numpy as np

# 화면에 소수 둘째 자리까지만 보여요. 값은 그대로예요 (가이드 "시작하기 전에")
np.set_printoptions(precision=2, suppress=True)

# 이 파일이 어디서 실행되든 한 칸 위의 data 폴더를 찾아요
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
DIE = os.path.join(DATA, "11_diecasting_series.csv")
COOL = os.path.join(DATA, "11_hydraulic_cooler.csv")

die = np.loadtxt(DIE, delimiter=",", skiprows=1, encoding="utf-8-sig")
tick = die[:, 0]
cyl = die[:, 2]
clamp = die[:, 4]

cool = np.genfromtxt(COOL, delimiter=",", skip_header=1, encoding="utf-8-sig")
cycle = cool[:, 0]
vib = cool[:, 2]
eff = cool[:, 3]
status = cool[:, 5]


# ---------------------------------------------------------------------
# 문제 1. 결과 예측하기 - 쌓는 방향과 axis
# ---------------------------------------------------------------------
print("[문제 1]")
a = np.array([1.0, 2.0, 3.0])
b = np.array([5.0, 6.0, 7.0])
both = np.column_stack([a, b])
print(both.shape)
print(np.vstack([a, b]).shape)
print(np.hstack([a, b]).shape)
print(both.sum(axis=0))
print(both.sum(axis=1))
# 해설
#   column_stack 은 a, b 를 "칸" 으로 세워요 -> 3줄 2칸 (3, 2)
#   vstack 은 a, b 를 "줄" 로 쌓아요         -> 2줄 3칸 (2, 3)
#   hstack 은 한 줄로 이어 붙여요            -> 6개짜리 1차원 (6,)
#   both 는 [[1, 5], [2, 6], [3, 7]] 이에요.
#   axis=0 은 세로로(열마다) 더해요: 1+2+3=6, 5+6+7=18
#   axis=1 은 가로로(줄마다) 더해요: 1+5=6, 2+6=8, 3+7=10


# ---------------------------------------------------------------------
# 문제 2. 결과 예측하기 - nan 이 섞이면
# ---------------------------------------------------------------------
print("[문제 2]")
x = np.array([3.0, np.nan, 5.0, 10.0])
print(x.mean())
print(np.nanmean(x))
print((x == np.nan).sum())
print(np.isnan(x).sum())
print((x > 4).sum() + (x <= 4).sum())
# 해설
#   x.mean()              nan 이 하나라도 있으면 평균도 nan 이에요 (함정 ①)
#   np.nanmean(x)         nan 을 빼고 3개로 나눠요: (3 + 5 + 10) / 3 = 6.0
#   (x == np.nan).sum()   nan == nan 은 False 라서 0개를 찾아요 (함정 ②)
#   np.isnan(x).sum()     nan 은 isnan 으로 찾아요 -> 1개
#   마지막 줄             nan 은 > 4 에도 <= 4 에도 False 라서 빠져요. 4 가 아니라 3 이에요.


# ---------------------------------------------------------------------
# 문제 3. 두 센서를 따로 읽어 하나로 묶기
# ---------------------------------------------------------------------
print("[문제 3]")
inj = np.loadtxt(DIE, delimiter=",", skiprows=1, usecols=3, encoding="utf-8-sig")
force = np.loadtxt(DIE, delimiter=",", skiprows=1, usecols=4, encoding="utf-8-sig")
press = np.column_stack([inj, force])
print(press.shape)
print(press[:3])
print(press.mean(axis=0))
# 해설: usecols 번호만 바꿔 두 번 읽고, column_stack 으로 칸 두 개짜리 표를 만들어요.
#       axis=0 은 "열마다" 라서 평균이 2개(주조압력, 형체력) 나와요.


# ---------------------------------------------------------------------
# 문제 4. 진동의 빈 칸 세고 검산하기
# ---------------------------------------------------------------------
print("[문제 4]")
print("빈 칸 개수:", np.isnan(vib).sum(), "/ 시점", cycle[np.isnan(vib)].astype(int))
high = (vib >= 0.55).sum()
low = (vib < 0.55).sum()
empty = np.isnan(vib).sum()
print("0.55 이상", high, "/ 미만", low, "/ 빈 칸", empty, "/ 합", high + low + empty)
before = np.nanmean(vib[cycle <= 45])
broken = vib[status == 1].mean()
print("고장 전 평균 %.3f / 고장 때 평균 %.3f" % (before, broken))
# 해설
#   비교(>=, <)로 세면 nan 은 양쪽 다 False 라서 빠져요. 그래서 빈 칸 개수를 따로 더해야 50 이 맞아요.
#   vib[cycle <= 45] 에는 빈 칸이 섞여 있어서 nanmean 을 써요.
#   vib[status == 1] 은 47~50 네 값이고 빈 칸이 없어서 그냥 mean 으로 충분해요.


# ---------------------------------------------------------------------
# 문제 5. 냉각효율을 같은 자로 재기
# ---------------------------------------------------------------------
print("[문제 5]")
zeff = (eff - eff.mean()) / eff.std()
print("|Z| > 3:", (np.abs(zeff) > 3).sum(), "개 / 시점", cycle[np.abs(zeff) > 3].astype(int))
print("가장 낮은 Z %.2f / 그 시점 %d" % (zeff.min(), cycle[zeff.argmin()]))
scaled = (eff - eff.min()) / (eff.max() - eff.min())
print("정규화 0.9 이상:", (scaled >= 0.9).sum(), "개")
# 해설
#   Z 가 음수로 크면 "평균보다 한참 아래" 예요. 냉각효율은 고장 때 떨어져서 Z 가 -3.4 까지 내려가요.
#   argmin 은 가장 작은 값의 "자리" 를 줘요. 그 자리로 cycle 에서 시점을 꺼내요.
#   정규화하면 낮게 튄 값 4개가 0 쪽을 차지해서, 평소 값 46개가 전부 0.9 위로 몰려요.
#   튀는 값이 자를 늘려 평소 값이 한쪽에 뭉치는 것, 실습 파일 8-1 에서 본 정규화의 약점이에요.


# ---------------------------------------------------------------------
# 문제 6. 실린더압력을 사분위수(IQR)로 검산하기
# ---------------------------------------------------------------------
print("[문제 6]")
z_cyl = np.abs(cyl - cyl.mean()) / cyl.std()
print("1차 3시그마 밖:", (z_cyl > 3).sum(), "개")
q1, q3 = np.percentile(cyl, [25, 75])
iqr = q3 - q1
low_b, high_b = q1 - 1.5 * iqr, q3 + 1.5 * iqr
print("Q1 %.1f / Q3 %.1f / IQR %.1f" % (q1, q3, iqr))
print("경계: %.1f 아래 또는 %.1f 위" % (low_b, high_b))
out = (cyl < low_b) | (cyl > high_b)
print("바깥:", out.sum(), "개 / 시점", tick[out].astype(int), "/ 값", cyl[out])
# 해설
#   평균과 표준편차로 재면 0개예요. 낮게 떨어진 다섯 값이 표준편차를 키워 자기를 숨겼어요 (함정 ④).
#   사분위수는 줄 세운 자리(25%, 75%)만 보니까 그 다섯 값에 끌려가지 않아요.
#   그래서 반복 없이 한 번에 다섯 개를 찾아요. 실습 파일 실습 ② 의 답 [43 45 47 48 50] 과 같아요.


# ---------------------------------------------------------------------
# 문제 7. 형체력의 급변 찾기 (차분과 이동평균)
# ---------------------------------------------------------------------
print("[문제 7]")
gap = np.diff(clamp)
print("차분 개수:", gap.size)
print("가장 크게 오른 곳 %.1f (시점 %d -> %d)" % (gap.max(), tick[gap.argmax()], tick[gap.argmax() + 1]))
print("가장 크게 내린 곳 %.1f (시점 %d -> %d)" % (gap.min(), tick[gap.argmin()], tick[gap.argmin() + 1]))
print("50 넘게 변한 곳:", (np.abs(gap) > 50).sum(), "개 / 시작 시점", tick[:-1][np.abs(gap) > 50].astype(int))
ma = np.convolve(clamp, np.ones(3) / 3, mode="valid")
print("이동평균 개수 %d / 원본 최소 %.1f -> 이동평균 최소 %.2f" % (ma.size, clamp.min(), ma.min()))
# 해설
#   gap[i] 는 "i+1 번째 값 - i 번째 값" 이에요. 그래서 gap 의 자리 i 는 시점 tick[i] -> tick[i+1] 사이예요.
#   차분은 49개라서 시점도 tick[:-1] (마지막 하나를 뺀 49개) 와 짝지어요.
#   3개씩 이동평균을 내면 50 - 3 + 1 = 48개가 돼요.
#   원본의 222 가 이동평균에서는 245.33 으로 올라왔어요. 이웃과 섞여서 급변이 뭉개졌어요 (함정 ⑤).


# ---------------------------------------------------------------------
# 문제 8. 진동까지 넣어 네 센서로 투표하기 (도전)
# ---------------------------------------------------------------------
print("[문제 8]")
four = cool[:, 1:5]
zfour = np.abs((four - np.nanmean(four, axis=0)) / np.nanstd(four, axis=0))
hits = zfour > 2
votes = hits.sum(axis=1)
print("센서별로 걸린 개수:", hits.sum(axis=0))
print("Z 가 nan 인 칸 (센서별):", np.isnan(zfour).sum(axis=0))
print("votes 뒤 6개:", votes[-6:])
print("셋 이상 걸린 시점:", cycle[votes >= 3].astype(int))
print("status 와 같나:", np.array_equal(cycle[votes >= 3], cycle[status == 1]))
# 해설
#   cool[:, 1:5] 는 1번~4번 열(oil, vib, eff, power) 네 개를 한 번에 잘라 와요. 5 는 안 들어가요.
#   진동에 빈 칸이 있어서 nanmean, nanstd 를 axis=0 으로 써요. 그래야 진동 열의 평균이 nan 이 안 돼요.
#   그래도 빈 칸 6자리의 Z 는 nan 이에요. nan > 2 는 False 라서 그 6자리는 "판정을 못 한 것" 이에요.
#   네 센서 중 셋 이상이 동시에 걸린 시점이 status 의 고장 시점 [47 48 49 50] 과 같아요.
#   전력(power)은 혼자 [15 30 36] 에서 걸리지만 다른 센서가 같이 안 걸려서 투표에서 걸러져요.
