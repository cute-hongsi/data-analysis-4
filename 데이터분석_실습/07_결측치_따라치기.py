# =====================================================================
#  07단원 따라 치기 - 가이드 K1~K8의 작은 예시를 직접 쳐 보는 손 풀기
# =====================================================================
#
#  확인 문제(07_결측치_문제.py)보다 쉬운 연습이에요.
#  가이드에서 본 예시를 내 손으로 치고, 조금씩 끊어서 실행해 봐요.
#
#  사용법
#    1) 가이드(07_결측치_가이드.md 미리보기)와 이 파일을 나란히 띄워요.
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
#    - pd.DataFrame({ ... }) 처럼 괄호가 여러 줄에 걸친 것도 첫 줄부터 닫는 괄호 줄까지 한꺼번에 골라요.
#    - 표가 찍힐 때 한글 때문에 칸이 삐뚤게 보일 수 있어요. 숫자만 같으면 맞아요.
#    - ModuleNotFoundError: No module named 'pandas' 가 나오면
#      Ctrl + Shift + P → Python: Select Interpreter → 경로에 pythoncore-3.15-64 가 있는 것을 골라요.
#      그 파이썬에만 pandas·numpy가 있어요.
#    - 파일 전체를 ▶ 버튼으로 실행해도 돼요. 처음 상태에서는 아무것도 안 찍혀요.
#    - 기대 결과는 pandas 3.1.1, NumPy 2.5.4 로 실제로 실행해서 적었어요.
# =====================================================================

# ----- 준비 줄: 맨 처음에 이 부분을 골라서 Shift + Enter 하세요 -----
# 이 부분은 준비 코드라 몰라도 돼요. (numpy·pandas 불러오기, K2에서 쓸 data 폴더 위치)
import os
import numpy as np
import pandas as pd

try:
    DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
except NameError:  # shortcut: Shift+Enter(터미널)로 실행하면 __file__ 이 없어서 이 컴퓨터 경로를 직접 씀, 저장소를 옮기면 고치기
    DATA = "C:/Users/lenovo/Documents/GitHub/data-analysis-4/data"


# ===== K1. 빈 칸 찾기 - == 는 안 되고 isna() 로 (가이드 K1) =====

# [K1-1] 하려는 일: 키 3개 중 빈 칸이 몇 개인지 01 방식(== 비교)으로 세어 봐요.
# 쳐 볼 코드:
#   h_list = [150.0, float("nan"), 148.0]
#   count = 0
#   for v in h_list:
#       if v == float("nan"):
#           count = count + 1
#
#   print(count)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   0
# 💡 nan 이 하나 있는데 0개예요. nan == nan 은 언제나 False 예요 (03 K4 함정 ②).

# [K1-2] 하려는 일: 03 방식 np.isnan 으로 세요.
# 쳐 볼 코드:
#   h_arr = np.array(h_list)
#   print(np.isnan(h_arr))
#   print(np.isnan(h_arr).sum())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [False  True False]
#   1

# [K1-3] 하려는 일: 같은 일을 pandas 의 isna() 로 해요.
# 쳐 볼 코드:
#   h = pd.Series(h_list)
#   print(h.isna())
#   print(h.isna().sum())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   0    False
#   1     True
#   2    False
#   dtype: bool
#   1
# 💡 np.isnan(배열) 처럼 함수에 넣지 않고, 열 뒤에 점을 찍어 h.isna() 로 불러요.

# [K1-4] 하려는 일: 글자 열의 빈 칸도 찾아요. np.isnan 은 글자를 못 다뤄요.
# 쳐 볼 코드:
#   names = ["가온", None, "다인"]
#   print(pd.Series(names).isna().tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [False, True, False]
# 💡 np.isnan(np.array(names)) 로 하면 TypeError: ufunc 'isnan' not supported ... 가 나요.

# [K1-5] 하려는 일: 0 은 빈 칸일까요? isna() 와 == 0 으로 따로 세요.
# 쳐 볼 코드:
#   p = pd.Series([1.32, 0.0, None])
#   print(p.isna().tolist())
#   print((p == 0).tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [False, False, True]
#   [False, True, False]
# 💡 0 은 "쟀더니 0" 이라는 적힌 값이에요. isna() 는 세지 않아요.


# ===== K2. True 를 더하면 개수, 평균내면 비율 (가이드 K2) =====

# [K2-1] 하려는 일: 키 5개 중 빈 칸 개수와 비율을 01 방식(for + if)으로 구해요.
# 쳐 볼 코드:
#   h_list = [150.0, float("nan"), 148.0, 155.0, float("nan")]
#   count = 0
#   for v in h_list:
#       if np.isnan(v):
#           count = count + 1
#
#   print(count, count / len(h_list))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   2 0.4

# [K2-2] 하려는 일: 같은 일을 isna() 에 .sum(), .mean() 을 붙여서 해요.
# 쳐 볼 코드:
#   h = pd.Series(h_list)
#   mask = h.isna()
#   print(mask.tolist())
#   print(mask.sum(), mask.mean())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [False, True, False, False, True]
#   2 0.4
# 💡 True 는 1, False 는 0 으로 계산돼요. sum = 개수, mean = 비율(0~1). % 는 100 을 곱해요.

# [K2-3] 하려는 일: 작은 표 kids 를 만들고, 열마다 빈 칸 수를 세요.
# 쳐 볼 코드:
#   kids = pd.DataFrame({
#       "이름": ["가온", "나래", "다인", "라희", "마루"],
#       "키": [150.0, None, 148.0, 155.0, None],
#       "몸무게": [42.0, 45.0, None, 50.0, 47.0],
#   })
#   print(kids.isna().sum())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   이름     0
#   키      2
#   몸무게    1
#   dtype: int64

# [K2-4] 하려는 일: 표 전체의 빈 칸 수, 그리고 열별 % 를 봐요.
# 쳐 볼 코드:
#   print(kids.isna().sum().sum())
#   print(kids.isna().mean() * 100)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   3
#   이름      0.0
#   키      40.0
#   몸무게    20.0
#   dtype: float64
# 💡 .sum() 을 한 번 더 붙이면 열별 숫자 3개를 다시 더해서 표 전체가 돼요.

# [K2-5] 하려는 일: 진짜 파일 15_사출성형_공정.csv 를 읽고 빈 칸을 세요.
# 쳐 볼 코드:
#   PROC = os.path.join(DATA, "15_사출성형_공정.csv")
#   df = pd.read_csv(PROC, encoding="utf-8-sig")
#   print(df.shape)
#   print(df.isna().sum().sum())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   (250, 22)
#   475


# ===== K3. 평균은 빈 칸을 조용히 건너뛰어요 (가이드 K3) =====

# [K3-1] 하려는 일: 03 방식으로 [10, 빈칸, 20] 의 평균을 내요.
# 쳐 볼 코드:
#   raw = [10.0, float("nan"), 20.0]
#   x = np.array(raw)
#   print(x.mean(), np.nanmean(x))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   nan 15.0

# [K3-2] 하려는 일: 같은 값을 pandas 의 mean() 으로 내요.
# 쳐 볼 코드:
#   s = pd.Series(raw)
#   print(s.mean())
#   print(s.mean(skipna=False))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   15.0
#   nan
# 💡 pandas 는 빈 칸 건너뛰기(skipna=True)가 기본이에요. 03 의 nanmean 과 같아요. 아무 표시가 없으니 내가 먼저 세어요.

# [K3-3] 하려는 일: 몇 개로 나눈 평균인지 확인해요.
# 쳐 볼 코드:
#   print(s.count(), len(s))
#   print(s.sum(), s.sum() / len(s))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   2 3
#   30.0 10.0
# 💡 count 와 len 이 다르면 빈 칸이 있어요. 30 / 3 = 10.0 은 빈 칸을 0 으로 친 평균이에요.

# [K3-4] 하려는 일: 한 칸씩 하는 계산은 빈 칸을 어떻게 할까요?
# 쳐 볼 코드:
#   print((s + 1).tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [11.0, nan, 21.0]
# 💡 모르는 값에 1 을 더해도 모르는 값이에요. 그 자리는 nan 으로 남아요.


# ===== K4. 숫자로 위장한 빈 칸 - na_values (가이드 K4) =====

# [K4-1] 하려는 일: 03 방식(np.where)으로 999 를 nan 으로 바꾸고 평균을 내요.
# 쳐 볼 코드:
#   t = np.array([200.5, 999.0, 201.0])
#   t2 = np.where(t == 999, np.nan, t)
#   print(t2)
#   print(np.nanmean(t2))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [200.5   nan 201. ]
#   200.75

# [K4-2] 하려는 일: 글자를 CSV 처럼 그냥 읽어요. 999 가 값으로 들어와요.
# 쳐 볼 코드:
#   import io
#   text = """온도,압력,불량
#   200.5,1.3,0
#   999,1.4,0
#   201.0,0,1
#   """
#   raw = pd.read_csv(io.StringIO(text))
#   print(raw["온도"].mean())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   466.8333333333333
# 💡 text 의 둘째 줄부터는 맨 앞에 공백 없이 쳐요. 공백이 들어가면 값이 달라져요.

# [K4-3] 하려는 일: na_values 사전으로 "온도의 999, 압력의 0 은 빈 칸" 이라고 알려 주며 읽어요.
# 쳐 볼 코드:
#   good = pd.read_csv(io.StringIO(text), na_values={"온도": [999], "압력": [0]})
#   print(good)
#   print(good["온도"].mean())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#         온도   압력  불량
#   0  200.5  1.3   0
#   1    NaN  1.4   0
#   2  201.0  NaN   1
#   200.75
# 💡 불량 열의 0 은 그대로예요. 규칙에 안 적었으니까요.

# [K4-4] 하려는 일: 사전 대신 목록으로 주면 어떻게 되는지 봐요 (사고 1).
# 쳐 볼 코드:
#   bad = pd.read_csv(io.StringIO(text), na_values=[0])
#   print(bad["불량"].tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [nan, nan, 1.0]
# 💡 목록은 "모든 열" 이에요. 정상(0) 기록이 오류 없이 사라졌어요.

# [K4-5] 하려는 일: 열 이름을 틀리게 적으면 어떻게 되는지 봐요 (사고 2).
# 쳐 볼 코드:
#   typo = pd.read_csv(io.StringIO(text), na_values={"온 도": [999]})
#   print(typo["온도"].tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [200.5, 999.0, 201.0]
# 💡 오류가 안 나요. 그래서 규칙을 준 뒤에는 빈 칸 합계가 바뀌었는지 꼭 세어 봐요.

# [K4-6] 하려는 일: 글자 열의 공백 칸을 빈 칸으로 바꿔요. strip 먼저, replace 나중.
# 쳐 볼 코드:
#   text_s = pd.Series(["1호기", "   ", "", None], dtype="string")
#   print(text_s.isna().sum())
#   fixed = text_s.str.strip().replace("", pd.NA)
#   print(fixed.tolist())
#   print(fixed.isna().sum())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   1
#   ['1호기', <NA>, <NA>, <NA>]
#   3
# 💡 순서를 바꿔 text_s.replace("", pd.NA).str.strip() 으로 하면 2 개만 잡혀요.


# ===== K5. 어디가 비었나 - axis=1, & | ^ (가이드 K5) =====

# [K5-1] 하려는 일: 줄(아이)마다 빈 칸 수를 세요.
# 쳐 볼 코드:
#   kids = pd.DataFrame({
#       "이름": ["가온", "나래", "다인", "라희", "마루"],
#       "키": [150.0, None, 148.0, 155.0, None],
#       "몸무게": [42.0, 45.0, None, 50.0, 47.0],
#   })
#   print(kids.isna().sum(axis=1).tolist())
#   print(kids.isna().any(axis=1).tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [0, 1, 1, 0, 1]
#   [False, True, True, False, True]
# 💡 axis=1 은 결과 개수 = 줄 수(5). any 는 "하나라도 비었나" 예요.

# [K5-2] 하려는 일: 줄 방향 합과 열 방향 합이 같은지 검산해요.
# 쳐 볼 코드:
#   per_row = kids.isna().sum(axis=1)
#   print(per_row.sum(), kids.isna().sum().sum())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   3 3

# [K5-3] 하려는 일: 빈 칸이 2개씩인 두 열이 같은 줄에서 비었는지 & 와 | 로 세요.
# 쳐 볼 코드:
#   four = pd.DataFrame({
#       "압력": [None, None, 1.2, 1.3],
#       "전환": [5.0, None, None, 5.2],
#       "속도": [None, None, 78.1, 78.2],
#       "감압": [None, None, 0.32, 0.31],
#   })
#   a = four["압력"].isna()
#   b = four["전환"].isna()
#   print((a & b).sum(), (a | b).sum())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   1 3
# 💡 개수는 2 와 2 로 같은데 같은 줄에서 빈 건 1 줄뿐이에요.

# [K5-4] 하려는 일: "한쪽만 빈 줄"(^)을 세고, 다른 두 열(속도·감압)도 & | 로 비교해요.
# 쳐 볼 코드:
#   print((a ^ b).sum())
#   c = four["속도"].isna()
#   d = four["감압"].isna()
#   print((c & d).sum(), (c | d).sum())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   2
#   2 2
# 💡 & 와 | 가 같으면 완전히 같은 줄에서 빈 거예요.


# ===== K6. 지우기 - dropna 와 받아 적기 (가이드 K6) =====

# [K6-1] 하려는 일: 빈 칸이 하나라도 있는 줄을 지워요.
# 쳐 볼 코드:
#   kids = pd.DataFrame({
#       "이름": ["가온", "나래", "다인", "라희", "마루"],
#       "키": [150.0, None, 148.0, 155.0, None],
#       "몸무게": [42.0, 45.0, None, 50.0, 47.0],
#   })
#   print(kids.dropna())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#      이름      키   몸무게
#   0  가온  150.0  42.0
#   3  라희  155.0  50.0

# [K6-2] 하려는 일: subset 으로 몸무게 열만 보고 지워요.
# 쳐 볼 코드:
#   print(kids.dropna(subset=["몸무게"])["이름"].tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   ['가온', '나래', '라희', '마루']

# [K6-3] 하려는 일: 줄마다 적힌 칸 수를 보고, thresh 로 지워요.
# 쳐 볼 코드:
#   print(kids.notna().sum(axis=1).tolist())
#   print(kids.dropna(thresh=3)["이름"].tolist())
#   print(kids.dropna(thresh=2)["이름"].tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [3, 2, 2, 3, 2]
#   ['가온', '라희']
#   ['가온', '나래', '다인', '라희', '마루']
# 💡 thresh = "적힌 칸이 최소 몇 개" 예요. 빈 칸 수가 아니에요.

# [K6-4] 하려는 일: dropna 를 받아 적지 않으면 어떻게 되는지 봐요.
# 쳐 볼 코드:
#   kids.dropna()
#   print(len(kids))
#   kids2 = kids.dropna()
#   print(len(kids), len(kids2))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   5
#   5 2
# 💡 dropna 는 새 표를 돌려줄 뿐이에요. 변수에 받아 적어야 남아요. fillna 도 같아요.

# [K6-5] 하려는 일: how 와 thresh 를 같이 주면 어떻게 되는지 봐요.
# 쳐 볼 코드:
#   kids.dropna(how="all", thresh=2)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과 (오류가 나는 게 정상이에요. 오류 메시지의 마지막 줄):
#   TypeError: You cannot set both the how and thresh arguments at the same time.


# ===== K7. 채우기 - fillna (가이드 K7) =====

# [K7-1] 하려는 일: 키의 빈 칸을 01 방식(for + if/else)으로 0 으로 채워요.
# 쳐 볼 코드:
#   h_list = [150.0, float("nan"), 148.0, 155.0, float("nan")]
#   zero = []
#   for v in h_list:
#       if np.isnan(v):
#           zero.append(0.0)
#       else:
#           zero.append(v)
#
#   print(zero)
#   print(sum(zero) / len(zero))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [150.0, 0.0, 148.0, 155.0, 0.0]
#   90.6
# 💡 한 줄로 쓰면 zero = [0.0 if np.isnan(v) else v for v in h_list] 예요.

# [K7-2] 하려는 일: 같은 일을 fillna(0) 으로 하고, 원래 평균과 비교해요.
# 쳐 볼 코드:
#   h = pd.Series(h_list)
#   print(h.fillna(0).tolist())
#   print(h.mean(), h.fillna(0).mean())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [150.0, 0.0, 148.0, 155.0, 0.0]
#   151.0 90.6
# 💡 0 으로 채우면 "키 0cm 인 아이" 라는 없는 사실이 생겨요.

# [K7-3] 하려는 일: 튄 값 100 이 있을 때 평균과 중앙값으로 각각 채워요.
# 쳐 볼 코드:
#   s = pd.Series([1, 2, 3, 4, 100, None])
#   print(s.mean(), s.median())
#   print(s.fillna(s.mean()).tolist())
#   print(s.fillna(s.median()).tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   22.0 3.0
#   [1.0, 2.0, 3.0, 4.0, 100.0, 22.0]
#   [1.0, 2.0, 3.0, 4.0, 100.0, 3.0]

# [K7-4] 하려는 일: 채우기 전에 마스크를 적어 두고, 채운 뒤 표준편차를 비교해요.
# 쳐 볼 코드:
#   mask = h.isna()
#   filled = h.fillna(h.mean())
#   print(filled[mask].tolist())
#   print(round(h.std(), 2), round(filled.std(), 2))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [151.0, 151.0]
#   3.61 2.55
# 💡 평균은 그대로인데 흩어짐(표준편차)이 줄었어요. 03 K5 에서 본 것과 같아요.

# [K7-5] 하려는 일: 글자 열을 최빈값으로 채워요. 동률이면 어떻게 되는지도 봐요.
# 쳐 볼 코드:
#   g = pd.Series(["L", "L", None, "M"])
#   print(g.mode().tolist())
#   print(g.fillna(g.mode().iloc[0]).tolist())
#   print(pd.Series(["A", "B", None]).mode().tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   ['L']
#   ['L', 'L', 'L', 'M']
#   ['A', 'B']
# 💡 동률이면 .iloc[0] 이 근거 없이 앞의 A 를 골라요. 코드는 멈추지 않아요.

# [K7-6] 하려는 일: 표의 두 열을 열마다 자기 중앙값으로 한 번에 채워요.
# 쳐 볼 코드:
#   kids = pd.DataFrame({
#       "이름": ["가온", "나래", "다인", "라희", "마루"],
#       "키": [150.0, None, 148.0, 155.0, None],
#       "몸무게": [42.0, 45.0, None, 50.0, 47.0],
#   })
#   med = kids[["키", "몸무게"]].median()
#   print(med.tolist())
#   print(kids[["키", "몸무게"]].fillna(med))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [150.0, 46.0]
#          키   몸무게
#   0  150.0  42.0
#   1  150.0  45.0
#   2  148.0  46.0
#   3  155.0  50.0
#   4  150.0  47.0
# 💡 키의 빈 칸은 키 중앙값(150), 몸무게의 빈 칸은 몸무게 중앙값(46)으로 찼어요.


# ===== K8. 앞값·그룹별로 채우기 - ffill 과 transform (가이드 K8) =====

# [K8-1] 하려는 일: 빈 칸을 바로 앞 값으로 채워요. 01 방식(마지막으로 본 값 들고 다니기)이에요.
# 쳐 볼 코드:
#   temps = [float("nan"), 73.0, float("nan"), float("nan"), 75.0]
#   out = []
#   last = float("nan")
#   for v in temps:
#       if np.isnan(v):
#           out.append(last)
#       else:
#           out.append(v)
#           last = v
#
#   print(out)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [nan, 73.0, 73.0, 73.0, 75.0]

# [K8-2] 하려는 일: 같은 일을 ffill 로 하고, limit=1 과 bfill 도 비교해요.
# 쳐 볼 코드:
#   row = pd.Series(temps)
#   print(row.ffill().tolist())
#   print(row.ffill(limit=1).tolist())
#   print(row.bfill().tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [nan, 73.0, 73.0, 73.0, 75.0]
#   [nan, 73.0, 73.0, nan, 75.0]
#   [73.0, 73.0, 75.0, 75.0, 75.0]
# 💡 limit=1 은 연속 빈 칸 중 한 칸까지만. bfill 은 나중 값을 끌어와요.

# [K8-3] 하려는 일: 설비가 섞인 열을 그냥 ffill 할 때와 groupby 로 나눠 ffill 할 때를 비교해요.
# 쳐 볼 코드:
#   pair = pd.DataFrame({"설비": ["A", "A", "B", "B"], "온도": [100.0, 101.0, None, 200.0]})
#   print(pair["온도"].ffill().tolist())
#   print(pair.groupby("설비")["온도"].ffill().tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [100.0, 101.0, 101.0, 200.0]
#   [100.0, 101.0, nan, 200.0]
# 💡 그냥 ffill 하면 B 의 첫 칸에 A 의 101.0 이 넘어와요. "모른다" 가 "101도" 보다 정직해요.

# [K8-4] 하려는 일: 설비 평균을 줄마다 붙이고(transform), 그 값으로 빈 칸을 채워요.
# 쳐 볼 코드:
#   two = pd.DataFrame({
#       "설비": ["A", "A", "A", "B", "B", "B"],
#       "온도": [100.0, 102.0, None, 200.0, 202.0, None],
#   })
#   gmean = two.groupby("설비")["온도"].transform("mean")
#   print(gmean.tolist())
#   print(two["온도"].fillna(two["온도"].mean()).tolist())
#   print(two["온도"].fillna(gmean).tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [101.0, 101.0, 101.0, 201.0, 201.0, 201.0]
#   [100.0, 102.0, 151.0, 200.0, 202.0, 151.0]
#   [100.0, 102.0, 101.0, 200.0, 202.0, 201.0]
# 💡 전체 평균 151.0 은 A 에도 B 에도 없는 온도예요. 그룹 평균은 각자 제 그룹의 값이에요.


# =====================================================================
# 다 쳤으면 확인 문제(07_결측치_문제.py)로 가세요.
# =====================================================================
