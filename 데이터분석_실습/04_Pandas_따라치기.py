# =====================================================================
#  04단원 따라 치기 - 가이드 K1~K8의 작은 예시를 직접 쳐 보는 손 풀기
# =====================================================================
#
#  확인 문제(04_Pandas_표열기와_구조보기_문제.py)보다 쉬운 연습이에요.
#  가이드에서 본 예시를 내 손으로 치고, 조금씩 끊어서 실행해 봐요.
#
#  사용법
#    1) 가이드(04_Pandas_표열기와_구조보기_가이드.md 미리보기)와 이 파일을 나란히 띄워요.
#    2) 단계마다 "쳐 볼 코드"를 보고, 그 아래 빈자리에 직접 타이핑해요. 복사하지 말고요.
#    3) 친 줄을 마우스로 골라서 Shift + Enter 를 눌러요. 아래 터미널에서 실행돼요.
#    4) 터미널에 나온 결과를 "기대 결과"와 비교해요. 똑같으면 맞게 친 거예요.
#
#  알아 둘 것
#    - 터미널은 앞에서 실행한 변수를 기억해요. 그래서 처음에는 아래 "준비 줄"부터
#      골라서 실행하고, 같은 K 안에서는 위 단계부터 순서대로 실행해요.
#    - K마다 첫 단계에서 필요한 값을 새로 만들어요. 그래서 K 하나만 골라서 해도 돼요.
#      (준비 줄은 언제나 먼저 실행해요.)
#    - for, if, with 처럼 들여 쓴 묶음은 첫 줄부터 묶음의 마지막 줄까지 한꺼번에 골라서 실행해요.
#      묶음이 끝나면 빈 줄을 하나 두고 다음 줄(print 등)을 써요. 터미널은 빈 줄을 보고 묶음이 끝난 걸 알아요.
#      그래도 SyntaxError 가 나면, 묶음과 그다음 줄을 따로 골라 실행해요.
#    - pandas 표는 한글 열 이름 때문에 칸이 조금 삐뚤게 보일 수 있어요. 한글이 2칸 폭이라서예요.
#      글자와 숫자가 기대 결과와 같으면 맞게 친 거예요.
#    - ModuleNotFoundError: No module named 'pandas' 가 나오면
#      Ctrl + Shift + P → Python: Select Interpreter → 경로에 pythoncore-3.15-64 가 있는 것을 골라요.
#      그 파이썬에만 numpy·pandas가 있어요. C:\Python315 는 없어요.
#    - K8 은 터미널이 있는 폴더에 연습용 csv 파일 몇 개를 만들어요. 확인한 뒤 지워도 돼요.
#    - 파일 전체를 ▶ 버튼으로 실행해도 돼요. 처음 상태에서는 아무것도 안 찍혀요.
# =====================================================================

# ----- 준비 줄: 맨 처음에 이 부분을 골라서 Shift + Enter 하세요 -----
# 이 부분은 준비 코드라 몰라도 돼요. (numpy·pandas 불러오기, 화면 설정, K3에서 쓸 data 폴더 위치)
import os
import numpy as np
import pandas as pd

np.set_printoptions(precision=2, suppress=True)

try:
    DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
except NameError:  # shortcut: Shift+Enter(터미널)로 실행하면 __file__ 이 없어서 이 컴퓨터 경로를 직접 씀, 저장소를 옮기면 고치기
    DATA = "C:/Users/lenovo/Documents/GitHub/data-analysis-4/data"


# ===== K1. 표 만들기 - pd.DataFrame({...}) (가이드 K1) =====

# [K1-1] 하려는 일: 이름 3개와 점수 3개를 같은 자리끼리 짝지어 한 줄씩 담아요. 01 방식이에요.
# 쳐 볼 코드:
#   names = ["A", "B", "C"]
#   scores = [70, 85, 90]
#   rows = []
#   for i in range(3):
#       rows.append([names[i], scores[i]])
#
#   print(rows)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [['A', 70], ['B', 85], ['C', 90]]

# [K1-2] 하려는 일: 같은 두 리스트를 np.column_stack 으로 묶어요. (03 K2)
# 쳐 볼 코드:
#   arr = np.column_stack([names, scores])
#   print(arr)
#   print(arr.dtype)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [['A' '70']
#    ['B' '85']
#    ['C' '90']]
#   <U21
# 💡 배열은 자료형이 하나뿐이라 점수 70 이 글자 '70' 이 됐어요. <U21 은 "글자 배열"이에요.

# [K1-3] 하려는 일: 같은 일을 pd.DataFrame 으로 해요. 괄호 안은 딕셔너리예요.
# 쳐 볼 코드:
#   t = pd.DataFrame({
#       "이름": ["A", "B", "C"],
#       "점수": [70, 85, 90],
#   })
#   print(t)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#     이름  점수
#   0  A  70
#   1  B  85
#   2  C  90
# 💡 키가 열 이름, 값이 그 열에 세로로 들어갈 값이에요. 왼쪽 0 1 2 는 pandas 가 붙인 인덱스예요.

# [K1-4] 하려는 일: 열마다 자료형이 따로인지 봐요.
# 쳐 볼 코드:
#   print(t.dtypes)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   이름      str
#   점수    int64
#   dtype: object
# 💡 점수가 숫자(int64)로 남았어요. 맨 아래 dtype: object 줄은 꼬리표라 무시해요.

# [K1-5] 하려는 일: 리스트 길이가 다르면 어떻게 되나 봐요.
# 쳐 볼 코드:
#   pd.DataFrame({"이름": ["A", "B", "C"], "점수": [70, 85]})
# ↓ 여기에 직접 쳐 보세요


# 기대 결과 (오류가 나는 게 정상이에요. 오류 메시지의 마지막 줄):
#   ValueError: All arrays must be of the same length


# ===== K2. 열 하나 꺼내기 - 대괄호 한 겹과 두 겹 (가이드 K2) =====

# [K2-1] 하려는 일: 점수 열만 꺼내 평균을 내요. 01 방식이에요.
# 쳐 볼 코드:
#   rows = [["A", 70], ["B", 85], ["C", 90]]
#   score_list = []
#   for row in rows:
#       score_list.append(row[1])
#
#   print(score_list)
#   print(sum(score_list) / len(score_list))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [70, 85, 90]
#   81.66666666666667
# 💡 for 묶음을 한 줄로: score_list = [row[1] for row in rows]

# [K2-2] 하려는 일: 같은 일을 pandas 로 해요. 번호 대신 열 이름으로 꺼내요.
# 쳐 볼 코드:
#   t = pd.DataFrame({"이름": ["A", "B", "C"], "점수": [70, 85, 90]})
#   one = t["점수"]
#   print(one)
#   print(one.mean())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   0    70
#   1    85
#   2    90
#   Name: 점수, dtype: int64
#   81.66666666666667
# 💡 열 하나를 Series 라고 해요. 왼쪽은 인덱스, Name 은 어느 열에서 왔는지, dtype 은 자료형이에요.

# [K2-3] 하려는 일: 대괄호를 두 겹으로 쓰고, 한 겹과 종류·shape 를 비교해요.
# 쳐 볼 코드:
#   two = t[["점수"]]
#   print(two)
#   print(type(one).__name__, one.shape)
#   print(type(two).__name__, two.shape)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#      점수
#   0  70
#   1  85
#   2  90
#   Series (3,)
#   DataFrame (3, 1)
# 💡 함정 ②: 이름 하나면 Series, 목록이면 DataFrame 이에요. 숫자는 똑같아 보여서 shape 로 구별해요.

# [K2-4] 하려는 일: Series 를 표처럼 써 봐요. columns(열 이름 목록)는 표에만 있어요.
# 쳐 볼 코드:
#   one.columns
# ↓ 여기에 직접 쳐 보세요


# 기대 결과 (오류가 나는 게 정상이에요. 오류 메시지의 마지막 줄):
#   AttributeError: 'Series' object has no attribute 'columns'

# [K2-5] 하려는 일: Series 에서 값만 떼서 NumPy 배열로 바꿔요.
# 쳐 볼 코드:
#   arr = one.to_numpy()
#   print(arr)
#   print(type(arr).__name__, arr.dtype, arr.shape)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [70 85 90]
#   ndarray int64 (3,)

# [K2-6] 하려는 일: 점수마다 5점을 더한 새 열을 만들어요.
# 쳐 볼 코드:
#   t["보너스"] = t["점수"] + 5
#   print(t)
#   print(t.shape)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#     이름  점수  보너스
#   0  A  70   75
#   1  B  85   90
#   2  C  90   95
#   (3, 3)
# 💡 없는 열 이름에 = 로 값을 넣으면 새 열이 생겨요. + 5 는 02 K1 처럼 전부에 적용돼요.


# ===== K3. CSV 파일 읽기 - pd.read_csv + 손잡이 (가이드 K3) =====

# [K3-1] 하려는 일: 작은 표 파일을 01 방식(open + csv.reader)으로 읽어요.
# 쳐 볼 코드:
#   import csv
#   SMALL = os.path.join(DATA, "12_metro_small.csv")
#   with open(SMALL, encoding="utf-8-sig") as f:
#       r = csv.reader(f)
#       header = next(r)
#       rows = []
#       for row in r:
#           rows.append(row)
#
#   print(rows[0])
#   print(len(rows))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   ['2020-02-27 06:38:47', '9.3', '-0.02', '9.3', '51.3', '6.04', '가동']
#   30
# 💡 전부 따옴표 붙은 글자예요.

# [K3-2] 하려는 일: 같은 파일을 pd.read_csv 로 읽고 shape 부터 봐요.
# 쳐 볼 코드:
#   df = pd.read_csv(SMALL, encoding="utf-8-sig")
#   print(df.shape)
#   print(df.head(3))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   (30, 7)
#                     측정시각  압축압력  배출압력  저장압력  오일온도  모터전류 가동상태
#   0  2020-02-27 06:38:47  9.30 -0.02  9.30  51.3  6.04   가동
#   1  2020-02-27 07:28:21  8.55 -0.02  8.55  56.8  0.04   정지
#   2  2020-02-27 08:17:54  8.67 -0.02  8.67  55.7  0.03   정지
# 💡 열 이름, 숫자, 글자가 다 살아 있어요.

# [K3-3] 하려는 일: 세미콜론 파일을 그냥 읽어 봐요.
# 쳐 볼 코드:
#   SEMI = os.path.join(DATA, "12_metro_compressor_semicolon.csv")
#   bad = pd.read_csv(SEMI, encoding="utf-8-sig", nrows=3)
#   print(bad.shape)
#   print(list(bad.columns))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   (3, 1)
#   ['측정시각;압축압력;배출압력;저장압력;오일온도;모터전류;가동상태']
# 💡 함정 ①: 오류 없이 1칸이에요. 쉼표가 없으니 한 줄 전체가 한 칸이 됐어요.

# [K3-4] 하려는 일: 그 상태에서 열을 꺼내 봐요.
# 쳐 볼 코드:
#   bad["압축압력"]
# ↓ 여기에 직접 쳐 보세요


# 기대 결과 (오류가 나는 게 정상이에요. 오류 메시지의 마지막 줄):
#   KeyError: '압축압력'
# 💡 오류는 여기서 났지만 원인은 위의 read_csv 예요.

# [K3-5] 하려는 일: sep=";" 를 줘서 다시 읽어요.
# 쳐 볼 코드:
#   good = pd.read_csv(SEMI, encoding="utf-8-sig", nrows=3, sep=";")
#   print(good.shape)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   (3, 7)

# [K3-6] 하려는 일: header=None 으로 읽어서, 첫 줄이 값이 되는 걸 봐요.
# 쳐 볼 코드:
#   raw = pd.read_csv(SMALL, encoding="utf-8-sig", header=None)
#   print(raw.shape)
#   print(raw[1].dtype)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   (31, 7)
#   str
# 💡 30줄이 31줄이 됐고, 열 이름이 0~6 번호가 됐어요. raw[1] 은 1번 열(압축압력)인데 글자가 됐어요.

# [K3-7] 하려는 일: usecols 로 세 열만, 거기에 index_col 까지 줘요.
# 쳐 볼 코드:
#   picked = pd.read_csv(SMALL, encoding="utf-8-sig", usecols=["측정시각", "오일온도", "가동상태"])
#   print(picked.shape)
#   p3 = pd.read_csv(SMALL, encoding="utf-8-sig",
#                    usecols=["측정시각", "오일온도", "가동상태"], index_col="측정시각")
#   print(p3.shape)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   (30, 3)
#   (30, 2)
# 💡 index_col 로 준 측정시각은 행 이름표 자리로 옮겨 가서 칸 수에 안 들어가요.

# [K3-8] 하려는 일: 압축압력을 글자로 읽고 더해 봐요. (함정 ③)
# 쳐 볼 코드:
#   astext = pd.read_csv(SMALL, encoding="utf-8-sig", dtype={"압축압력": "str"}, nrows=2)
#   print(astext["압축압력"].sum())
#   astext["압축압력"].mean()
# ↓ 여기에 직접 쳐 보세요


# 기대 결과 (둘째 줄은 오류가 나는 게 정상이에요. 오류 메시지의 마지막 줄):
#   9.38.55
#   TypeError: Cannot perform reduction 'mean' with string dtype
# 💡 sum 은 오류 없이 글자를 이어 붙였어요. 오류 없는 쪽이 더 위험해요.

# [K3-9] 하려는 일: 측정시각을 날짜로 읽어 기록 기간을 재요. (함정 ⑧)
# 쳐 볼 코드:
#   d2 = pd.read_csv(SMALL, encoding="utf-8-sig", usecols=["측정시각"], parse_dates=["측정시각"])
#   print(d2["측정시각"].dtype)
#   print(d2["측정시각"].max() - d2["측정시각"].min())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   datetime64[us]
#   1 days 00:38:58
# 💡 parse_dates 없이 읽으면 dtype 이 str 이라 뺄셈이 TypeError 예요.


# ===== K4. 뼈대 보기 - shape · columns · index · dtypes · head · tail (가이드 K4) =====

# [K4-1] 하려는 일: 몇 줄 몇 칸인지 봐요.
# 쳐 볼 코드:
#   t = pd.DataFrame({"이름": ["A", "B", "C"], "점수": [70, 85, 90]})
#   print(t.shape)
#   print(t.shape[0], t.shape[1])
#   print(len(t))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   (3, 2)
#   3 2
#   3
# 💡 len(t) 는 줄 수만 줘요.

# [K4-2] 하려는 일: shape 에 괄호를 붙여 봐요.
# 쳐 볼 코드:
#   t.shape()
# ↓ 여기에 직접 쳐 보세요


# 기대 결과 (오류가 나는 게 정상이에요. 오류 메시지의 마지막 줄):
#   TypeError: 'tuple' object is not callable
# 💡 shape · columns · index · dtypes 는 괄호 없이 써요.

# [K4-3] 하려는 일: 열 이름과 행 이름표를 봐요.
# 쳐 볼 코드:
#   print(list(t.columns))
#   print(t.index)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   ['이름', '점수']
#   RangeIndex(start=0, stop=3, step=1)
# 💡 RangeIndex 는 range(0, 3, 1) 과 같은 규칙이에요. 0, 1, 2.

# [K4-4] 하려는 일: 앞 2줄, 뒤 1줄만 봐요.
# 쳐 볼 코드:
#   print(t.head(2))
#   print(t.tail(1))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#     이름  점수
#   0  A  70
#   1  B  85
#     이름  점수
#   2  C  90
# 💡 tail 은 인덱스 2 를 그대로 달고 와요. 인덱스는 자리 번호가 아니라 그 줄의 이름이에요.


# ===== K5. 빈 칸 찾기 - isna · count · info (가이드 K5) =====

# [K5-1] 하려는 일: 빈 칸이 섞인 값의 평균을 NumPy 와 pandas 로 비교해요.
# 쳐 볼 코드:
#   x = np.array([10.0, np.nan, 30.0])
#   print(x.mean())
#   s = pd.DataFrame({"이름": ["A", "B", "C"], "온도": [10.0, None, 30.0]})
#   print(s["온도"].mean())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   nan
#   20.0
# 💡 함정 ④의 뿌리: pandas 의 mean 은 빈 칸을 말없이 빼요. 20.0 = (10 + 30) / 2 예요.

# [K5-2] 하려는 일: 빈 칸 개수를 세요. 열 하나, 표 전체 둘 다요.
# 쳐 볼 코드:
#   print(s["온도"].isna().sum())
#   print(s.isna().sum())
#   print(s.isna().sum().sum())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   1
#   이름    0
#   온도    1
#   dtype: int64
#   1
# 💡 isna 는 03 의 np.isnan 과 같은 일이에요. 표에서는 sum 을 두 번 해야 숫자 하나가 돼요.

# [K5-3] 하려는 일: 값이 든 칸 수(평균의 분모)를 세요.
# 쳐 볼 코드:
#   print(s["온도"].count(), len(s))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   2 3

# [K5-4] 하려는 일: info() 로 한 화면에 봐요. print 로 감싸지 않아요.
# 쳐 볼 코드:
#   s.info()
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   <class 'pandas.DataFrame'>
#   RangeIndex: 3 entries, 0 to 2
#   Data columns (total 2 columns):
#    #   Column  Non-Null Count  Dtype
#   ---  ------  --------------  -----
#    0   이름      3 non-null      str
#    1   온도      2 non-null      float64
#   dtypes: float64(1), str(1)
#   memory usage: 180.0 bytes
# 💡 온도만 2 non-null. 3줄인데 값은 2개라 빈 칸 1개예요.

# [K5-5] 하려는 일: head 로만 보면 빈 칸을 놓치는지 봐요.
# 쳐 볼 코드:
#   big = pd.DataFrame({"v": [1.0, 2.0, 3.0, None, 5.0, 6.0]})
#   print(big.head(3).isna().sum().sum())
#   print(big.isna().sum().sum())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   0
#   1
# 💡 head 는 생김새, info 는 빈 칸.


# ===== K6. 숫자 열 재기 - describe · median · quantile · std (가이드 K6) =====

# [K6-1] 하려는 일: 점수 5개의 통계 여덟 가지를 describe() 한 번으로 봐요.
# 쳐 볼 코드:
#   t = pd.DataFrame({"점수": [60, 70, 80, 90, 100]})
#   print(t.describe())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#                  점수
#   count    5.000000
#   mean    80.000000
#   std     15.811388
#   min     60.000000
#   25%     70.000000
#   50%     80.000000
#   75%     90.000000
#   max    100.000000

# [K6-2] 하려는 일: 가운데 값과 25%·75% 자리를 따로 구해요.
# 쳐 볼 코드:
#   p = t["점수"]
#   print(p.median(), p.quantile(0.25), p.quantile(0.75))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   80.0 70.0 90.0
# 💡 NumPy 는 percentile(x, 25), pandas 는 quantile(0.25) 처럼 0~1 로 줘요.

# [K6-3] 하려는 일: 꺼짐(0)과 켜짐(6)이 섞인 전류의 평균과 가운데 값을 비교해요.
# 쳐 볼 코드:
#   m = pd.DataFrame({"전류": [0.0, 0.0, 0.0, 6.0, 6.0]})
#   print(m["전류"].mean(), m["전류"].median())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   2.4 0.0
# 💡 함정 ⑥: 전류가 2.4 였던 적은 없어요. 평균과 가운데 값이 크게 다르면 두 덩어리를 의심해요.

# [K6-4] 하려는 일: 같은 점수의 표준편차를 NumPy 와 pandas 로 비교해요.
# 쳐 볼 코드:
#   x = np.array([60, 70, 80, 90, 100])
#   print(x.std())
#   print(p.std())
#   print(p.std(ddof=0))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   14.142135623730951
#   15.811388300841896
#   14.142135623730951
# 💡 NumPy 는 N(5)으로, pandas 는 N-1(4)로 나누는 게 기본이에요. ddof=0 이면 pandas 도 N 이에요.

# [K6-5] 하려는 일: 글자 열이 섞인 표에 describe() 를 해서 열 수를 비교해요.
# 쳐 볼 코드:
#   g = pd.DataFrame({"상태": ["가동", "정지", "정지"], "전류": [6.0, 0.0, 0.0]})
#   print(g.shape[1], g.describe().shape[1])
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   2 1
# 💡 함정 ⑤: 글자 열은 말없이 빠져요. describe(include="all") 로 다 볼 수 있어요.

# [K6-6] 하려는 일: 가동 중인 줄의 전류만 골라 평균을 내요. (03 K5 와 같은 모양)
# 쳐 볼 코드:
#   m2 = pd.DataFrame({"전류": [0.0, 6.0, 0.0, 6.0], "상태": ["정지", "가동", "정지", "가동"]})
#   run = m2["전류"][m2["상태"] == "가동"]
#   print(run)
#   print(run.mean())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   1    6.0
#   3    6.0
#   Name: 전류, dtype: float64
#   6.0
# 💡 남은 줄이 원래 인덱스 1, 3 을 달고 와요. 이 고르기는 05 에서 제대로 배워요.


# ===== K7. 글자 열 세기 - value_counts · unique · nunique (가이드 K7) =====

# [K7-1] 하려는 일: 상태마다 몇 번 나왔는지 딕셔너리로 세요. 01 방식이에요.
# 쳐 볼 코드:
#   states = ["가동", "정지", "정지", "정지"]
#   kinds = {}
#   for s in states:
#       kinds[s] = kinds.get(s, 0) + 1
#
#   print(kinds)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   {'가동': 1, '정지': 3}

# [K7-2] 하려는 일: 같은 일을 value_counts() 로 해요. 비율로도 봐요.
# 쳐 볼 코드:
#   g = pd.DataFrame({"상태": ["가동", "정지", "정지", "정지"]})
#   print(g["상태"].value_counts())
#   print(g["상태"].value_counts(normalize=True))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   상태
#   정지    3
#   가동    1
#   Name: count, dtype: int64
#   상태
#   정지    0.75
#   가동    0.25
#   Name: proportion, dtype: float64
# 💡 많은 것부터 줄 세워요. 3 + 1 = 4 로 줄 수와 맞는지 검산해요.

# [K7-3] 하려는 일: 종류 목록과 종류 수를 봐요.
# 쳐 볼 코드:
#   print(g["상태"].unique().tolist())
#   print(g["상태"].nunique())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   ['가동', '정지']
#   2
# 💡 .tolist() 없이 찍으면 <StringArray> 꼬리표가 붙어요.

# [K7-4] 하려는 일: 0/1 열을 describe() 해 보고, 세어도 봐요. (함정 ⑦)
# 쳐 볼 코드:
#   d = pd.DataFrame({"압축기": [0, 1, 1, 1, 1]})
#   print(d["압축기"].min(), d["압축기"].quantile(0.25), d["압축기"].mean())
#   print(d["압축기"].value_counts())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   0 1.0 0.8
#   압축기
#   1    4
#   0    1
#   Name: count, dtype: int64
# 💡 describe() 의 min·25%·mean 줄과 같은 값이에요. min 은 0 인데 25% 가 1 이라 뜻이 없어요.
#    mean 0.8 은 "1의 비율 80%" 로 읽어요.


# ===== K8. 표 저장하기 - to_csv 와 index=False (가이드 K8) =====

# [K8-1] 하려는 일: 표를 그냥 저장하고 파일 내용을 글자 그대로 봐요.
# 쳐 볼 코드:
#   t = pd.DataFrame({"이름": ["A", "B", "C"], "점수": [70, 85, 90]})
#   t.to_csv("연습_그냥.csv", encoding="utf-8-sig")
#   print(open("연습_그냥.csv", encoding="utf-8-sig").read())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   ,이름,점수
#   0,A,70
#   1,B,85
#   2,C,90
#   (그 아래 빈 줄 하나)
# 💡 첫 줄이 쉼표로 시작하고, 원래 없던 인덱스 0 1 2 가 같이 저장됐어요.

# [K8-2] 하려는 일: 그 파일을 다시 읽어서 shape 와 열 이름을 봐요.
# 쳐 볼 코드:
#   back1 = pd.read_csv("연습_그냥.csv", encoding="utf-8-sig")
#   print(back1.shape, list(back1.columns))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   (3, 3) ['Unnamed: 0', '이름', '점수']
# 💡 함정 ⑨: 칸이 하나 늘었어요. 오류는 안 나요.

# [K8-3] 하려는 일: index=False 로 저장하고 다시 읽어서 원래 표와 비교해요.
# 쳐 볼 코드:
#   t.to_csv("연습_index없이.csv", encoding="utf-8-sig", index=False)
#   back2 = pd.read_csv("연습_index없이.csv", encoding="utf-8-sig")
#   print(back2.shape, list(back2.columns))
#   print(back1.equals(t), back2.equals(t))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   (3, 2) ['이름', '점수']
#   False True

# [K8-4] 하려는 일: 행 이름표가 진짜 정보인 요약표는 index_label 로 이름을 붙여 저장해요.
# 쳐 볼 코드:
#   summ = pd.DataFrame({"빈칸": t.isna().sum(), "종류수": t.nunique()})
#   summ.to_csv("연습_요약.csv", encoding="utf-8-sig", index_label="열이름")
#   print(open("연습_요약.csv", encoding="utf-8-sig").read())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   열이름,빈칸,종류수
#   이름,0,3
#   점수,0,3
#   (그 아래 빈 줄 하나)
# 💡 판별 한 줄: "이 행 이름표가 원래 데이터에 있던 값인가?" 아니면 index=False, 맞으면 index_label.


# =====================================================================
# 다 쳤으면 확인 문제(04_Pandas_표열기와_구조보기_문제.py)로 가세요.
# =====================================================================
