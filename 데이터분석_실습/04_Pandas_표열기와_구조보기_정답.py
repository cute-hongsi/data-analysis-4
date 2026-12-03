# =====================================================================
#  04단원 확인 문제 - 정답
# =====================================================================
#  먼저 04_Pandas_표열기와_구조보기_문제.py 를 스스로 풀어 본 다음에 여세요.
#  이 파일을 실행하면 모든 문제의 정답 결과가 찍혀요:
#      py 데이터분석_실습/04_Pandas_표열기와_구조보기_정답.py
# =====================================================================

import os

import pandas as pd

# 이 파일이 어디서 실행되든 한 칸 위의 data 폴더를 찾아요
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")

# 문제 8 에서 결과 파일을 저장할 폴더 (데이터분석_실습/outputs)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs")


# ---------------------------------------------------------------------
# 문제 1. 결과 예측하기 - 표의 크기
# ---------------------------------------------------------------------
print("[문제 1]")
t = pd.DataFrame({"이름": ["A", "B", "C"], "점수": [70, 85, 90]})
print(t.shape)
print(t["점수"].shape)
print(t[["점수"]].shape)
print(len(t), len(t.columns))
# 해설
#   t.shape            3줄 2칸짜리 표 -> (3, 2)
#   t["점수"].shape     대괄호 한 겹 = 열 하나(Series). 1차원이라 (3,) 처럼 쉼표 뒤가 비어요
#   t[["점수"]].shape   대괄호 두 겹 = 목록을 줬으니 표(DataFrame). (3, 1) 이에요
#   len(t)             표에 len 을 쓰면 "행 수" 만 줘요 -> 3
#   len(t.columns)     열 이름 목록의 길이 = 열 수 -> 2


# ---------------------------------------------------------------------
# 문제 2. 결과 예측하기 - 빈 칸이 있을 때
# ---------------------------------------------------------------------
print("[문제 2]")
s = pd.DataFrame({"온도": [10.0, None, 20.0, 30.0]})
print(len(s), s["온도"].count())
print(s["온도"].mean())
print(int(s.isna().sum().sum()))
# 해설
#   len(s) 는 줄 수 4, count() 는 "값이 든 칸" 수라서 빈 칸(None)을 빼고 3 이에요.
#   mean() 은 빈 칸을 말없이 빼고 (10 + 20 + 30) / 3 = 20.0 이에요.
#     4 로 나눈 15.0 이 아니에요! 분모가 3 이라는 걸 기억하세요.
#   isna().sum().sum() 은 칸마다 비었나 -> 열마다 세기 -> 전부 더하기 = 1


# ---------------------------------------------------------------------
# 문제 3. 파일 읽고 뼈대 보기
# ---------------------------------------------------------------------
print("[문제 3]")
digi = pd.read_csv(os.path.join(DATA, "12_metro_digital.csv"), encoding="utf-8-sig")
print(digi.shape)
print(list(digi.columns))
print(digi.dtypes.to_string())
# 해설: 읽자마자 shape 를 봐요. (120, 4) 면 120줄 4칸으로 제대로 읽힌 거예요.
#       0 과 1 만 있는 세 열은 소수점이 없어서 int64(정수)로 읽혔어요.


# ---------------------------------------------------------------------
# 문제 4. 구분자가 다른 파일 - 틀린 읽기와 맞는 읽기
# ---------------------------------------------------------------------
print("[문제 4]")
SEMI = os.path.join(DATA, "12_metro_compressor_semicolon.csv")
wrong = pd.read_csv(SEMI, encoding="utf-8-sig", nrows=50)
right = pd.read_csv(
    SEMI, encoding="utf-8-sig", sep=";", usecols=["저장압력", "모터전류"], nrows=50
)
print("sep 없이:", wrong.shape)
print("sep=';' :", right.shape, list(right.columns))
# 해설: sep 을 안 주면 쉼표로 자르는데, 이 파일에는 쉼표가 없어서 한 줄 전체가 한 칸이 돼요.
#       오류는 안 나고 shape 의 칸 수만 1 이에요. 그래서 읽은 뒤 shape 를 꼭 봐요.
#       손잡이(sep · usecols · nrows)는 쉼표로 이어서 한 번에 줄 수 있어요.


# ---------------------------------------------------------------------
# 문제 5. 빈 칸 세기 - 01단원 데이터를 pandas 로
# ---------------------------------------------------------------------
print("[문제 5]")
proc = pd.read_csv(os.path.join(DATA, "17_열처리_공정.csv"), encoding="utf-8-sig")
print(proc.isna().sum().to_string())
print("표 전체 빈 칸:", int(proc.isna().sum().sum()))
print("OP값:", proc["OP값"].count(), "개로 평균", round(proc["OP값"].mean(), 2))
# 해설: isna().sum() 은 열마다 빈 칸 수, 한 번 더 .sum() 하면 표 전체 빈 칸 수예요.
#       01단원에서 for + if 로 빈 칸을 건너뛰며 구한 "114 개로 평균 74.96" 이
#       pandas 에서는 count() 와 mean() 한 줄씩으로 나와요. mean() 이 빈 칸을 알아서 빼기 때문이에요.


# ---------------------------------------------------------------------
# 문제 6. 평균과 가운데 값, 표준편차 두 가지
# ---------------------------------------------------------------------
print("[문제 6]")
small = pd.read_csv(os.path.join(DATA, "12_metro_small.csv"), encoding="utf-8-sig")
p = small["압축압력"]
print("평균", round(p.mean(), 3), "/ 가운데 값", round(p.median(), 3))
print("평균이 더 큰가:", p.mean() > p.median())
print("std(N-1)", round(p.std(), 4), "/ std(N)", round(p.std(ddof=0), 4))
# 해설: 평균(8.895)이 가운데 값(8.655)보다 조금 커요. 큰 값 몇 개가 평균을 위로 끌어올렸어요.
#       모터전류(51배)처럼 크게 다르지는 않아서 "조금 치우쳤다" 정도로 읽어요.
#       std() 는 pandas 기본이 분모 N-1(여기서 29), ddof=0 을 주면 분모 N(30)이에요.
#       N 으로 나누면 조금 작아져요. 30개처럼 데이터가 적으면 차이가 눈에 보여요.


# ---------------------------------------------------------------------
# 문제 7. 숫자 열인데 세어 보기
# ---------------------------------------------------------------------
print("[문제 7]")
df = pd.read_csv(os.path.join(DATA, "12_metro_compressor.csv"), encoding="utf-8-sig")
dis = df["배출압력"]
print("종류 수:", dis.nunique())
print(dis.value_counts().to_string())
print("-0.02 의 비율:", round(dis.value_counts(normalize=True)[-0.02], 3))
# 해설: 배출압력은 float64(숫자) 열이지만 200줄에 값이 5가지뿐이에요.
#       describe() 의 평균 -0.02 만 보면 모르는 사실이에요. 세어 보니 거의 다(85.5%) -0.02 이고,
#       0.6 과 0.22 는 딱 한 번씩 나왔어요. 이렇게 드물게 튀는 값은 08단원(이상치)에서 다시 봐요.
#       value_counts(normalize=True) 의 결과도 Series 라서 [-0.02] 처럼 값 이름으로 꺼낼 수 있어요.


# ---------------------------------------------------------------------
# 문제 8. 요약표 만들어 저장하기 (도전)
# ---------------------------------------------------------------------
print("[문제 8]")
summary = pd.DataFrame(
    {
        "dtype": digi.dtypes.astype("str"),
        "값있는칸": digi.count(),
        "빈칸": digi.isna().sum(),
        "종류수": digi.nunique(),
    }
)
print(summary.to_string())
하나뿐 = []
for c in digi.columns:
    if digi[c].nunique() == 1:    # 그 열의 값 종류가 1가지면
        하나뿐.append(c)
print("종류가 하나뿐인 열:", 하나뿐)
# ↑ 위 코드를 한 줄로 줄이면 (실습 파일에서는 이렇게 써요):
# print("종류가 하나뿐인 열:", [c for c in digi.columns if digi[c].nunique() == 1])
# [한 줄로 바꾸는 순서]
#   ① .append( ) 괄호 안에 있던 것을 맨 앞에   → c
#   ② for 줄을 콜론(:) 빼고 그 뒤에           → for c in digi.columns
#   ③ if 줄을 콜론(:) 빼고 맨 뒤에            → if digi[c].nunique() == 1
#   ④ 전체를 대괄호 [ ] 로 감싸요             → [c for c in digi.columns if digi[c].nunique() == 1]
#   빈 리스트를 만드는 줄(하나뿐 = [])과 .append( ) 는 [ ] 가 대신 해 줘요.
#   마지막으로 print("종류가 하나뿐인 열:", 하나뿐) 에서 하나뿐 자리에 그 [ ... ] 를 그대로 넣으면 원래 한 줄이 돼요.

os.makedirs(OUT, exist_ok=True)
path = os.path.join(OUT, "04_digital_요약.csv")
summary.to_csv(path, encoding="utf-8-sig", index_label="열이름")
back = pd.read_csv(path, encoding="utf-8-sig")
print("다시 읽은 shape:", back.shape)
print("첫 줄:", open(path, encoding="utf-8-sig").readline().strip())
# 해설
#   pd.DataFrame({...}) 안의 네 값은 모두 "열마다 하나씩" 이라, 원래 열 이름 4개가 행 이름표가 돼요.
#   저압스위치는 120줄이 전부 0 이라 종류수가 1 이에요. "이 120줄 안에서는 전부 0" 까지만 말해요.
#   행 이름표(측정시각·압축기...)가 데이터라서 index=False 로 버리면 안 돼요.
#     대신 index_label="열이름" 으로 이름을 붙여 저장했어요. 그래서 다시 읽으면 (4, 4) 가 (4, 5) 가 되고,
#     늘어난 열의 이름이 Unnamed: 0 이 아니라 '열이름' 이에요. 내가 의도한 열이에요.
