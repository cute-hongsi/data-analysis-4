"""
19단원  1단원 종합 실습 - 제조 데이터 분석   (PDF 19_01)
==================================================
새 문법은 없음. 따로 배운 도구(Pandas·결측·이상치·통계·그래프)를 "순서대로 엮는" 날.
"열고, 살피고, 닦고, 재고, 그리고, 적는다"

PART 01  분석 워크플로우 7단계 (개념 정리)
PART 02  데이터 전처리 - 결측·이상치   실습 1~4  (SECOM)
PART 03  통계·시각화·리포트            실습 5~7  (SECOM)
PART 04  새 데이터 반복 적용           실습 8    (AI4I)

[데이터]
- SECOM : 슬라이드 secom_샘플.csv  ->  data/19_열처리_공정.csv (302행 22열, 판정 -1 통과 / 1 불량)
- AI4I  : 슬라이드 ai4i_샘플.csv   ->  data/19_ai4i_샘플.csv  (800행 8열, 고장여부 0/1)
  ※ SECOM 판정 개수는 이 파일 기준 통과 282 / 불량 20 (슬라이드는 285 / 17)

[결과물 두 가지]
  ① 정제 데이터셋 : 결측 0, 중복 0, 이상치 판단 완료  -> outputs/19단원/secom_정제완료.csv
  ② 분석 리포트   : 개요 · 전처리 · 발견 · 결론 4단

[주석 표기]  ★ = 핵심·자주 하는 실수   [더 알아보기] = 공식 문서에서 확인한 보충 설명과 출처
그래프 문법(histplot·boxplot·heatmap·subplots)은 17·18단원 파일에 자세히 있으니 함께 보세요.
"""

import os

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def dp(name):
    """실행 위치가 어디든 data 폴더를 찾아 주는 작은 도우미 함수"""
    here = os.path.dirname(os.path.abspath(__file__))
    for c in (
        os.path.join("data", name),
        os.path.join(here, "data", name),
        os.path.join(here, "..", "data", name),
    ):
        if os.path.exists(c):
            return c
    return os.path.join("data", name)


OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs", "19단원")
os.makedirs(OUT, exist_ok=True)

sns.set_theme(style="whitegrid")
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False

# ====================================================
# PART 01. 분석 워크플로우 설계
# ====================================================
#  STEP 1 불러오기     pd.read_csv()
#  STEP 2 구조 파악    shape · info()
#  STEP 3 결측 처리    fillna · drop        <- 안 하면 평균이 왜곡되거나 계산이 막힘
#  STEP 4 이상치·중복  IQR · duplicated      <- 두면 그래프가 찌그러져 패턴이 가려짐
#  STEP 5 통계·상관    describe · corr
#  STEP 6 시각화       histplot · heatmap
#  STEP 7 리포트       개요·전처리·발견·결론
#
#  ★ 각 단계는 앞 단계 결과 위에서만 제대로 작동 -> 순서가 굳어진 것
#    (단, 한 방향만은 아님: 통계 보다 이상하면 전처리로 돌아가도 됨)
#  ★ 데이터 분석의 80% 는 청소. 전처리가 시간의 절반 이상.
#
#  데이터 첫 점검 5가지 - 어떤 데이터든 첫 5분은 기계적으로
#    크기   df.shape
#    자료형 df.info()            숫자인 줄 알았는데 글자면 계산이 막힘
#    결측   df.isna().sum()
#    이상치 df.describe()        min·max 에 말이 안 되는 값(온도 142도 등)
#    중복   df.duplicated().sum()
#
#  SECOM 배경: 행 = 제품 하나, 열 = 센서 하나, 마지막 열 = 판정
#    불균형  : 불량이 아주 일부 -> 불량 그룹 평균은 우연에 크게 흔들림(해석 주의)
#    결측    : 센서 고장·측정 누락 시점
#    이상치  : 센서 오작동 or 진짜 공정 문제 -> 무엇이냐에 따라 처리가 정반대

# ====================================================
# PART 02. 데이터 전처리
# ====================================================
# ----------------------------------------------------
# 실습 1. SECOM 불러오기와 구조 진단
# ----------------------------------------------------
df = pd.read_csv(dp("19_열처리_공정.csv"), encoding="utf-8-sig")
print(df.shape)  # (302, 22)
print(df.head())
df.info()  # 측정시각만 object(글자), 나머지는 float/int
print(df["판정"].value_counts())  # -1: 282(통과), 1: 20(불량)  -> 불균형

# ----------------------------------------------------
# 실습 2. 요약 통계로 품질 진단
# ----------------------------------------------------
print(df.describe())
print(df.describe().loc["count"])  # 302 보다 작으면 그만큼 결측

ratio = (df.isna().sum() / len(df) * 100).round(1)  # 열별 결측 비율(%)
# 하나씩 풀어 보면
#   df.isna()        : 칸마다 비었으면 True
#   .sum()           : 열별 True 개수 (True=1, False=0 으로 더함) = 열별 결측 개수
#   / len(df) * 100  : 전체 행 수로 나눠 백분율
#   .round(1)        : 소수 첫째 자리까지
# [팁] df.isna().mean() * 100 도 같은 결과 (True/False 의 평균 = True 의 비율)
print(ratio.sort_values(ascending=False).head())  # sensor_12 40.4 / sensor_06·18 39.7 ...

# ● 결측 - 제거할까 채울까?  기준은 결측 비율
#   STEP1 비율 확인 -> STEP2 기준선 30% ->
#     초과: 정보가 너무 부족 -> 열 통째로 drop
#     이하: 중앙값으로 채우기 (평균보다 이상치에 덜 흔들림)
#   ※ 30% 는 절대 법칙이 아니라 처음 배울 때의 기준점
#
# ----------------------------------------------------
# 실습 3. 결측 처리 - 적용과 검증
# ----------------------------------------------------
drop_cols = ratio[ratio > 30].index.tolist()
print(drop_cols)  # ['sensor_06', 'sensor_12', 'sensor_18']

df_clean = df.drop(columns=drop_cols)
df_clean = df_clean.fillna(df_clean.median(numeric_only=True))  # 측정시각(글자)은 자동 제외
# df_clean.median(numeric_only=True) : 숫자 열마다 중앙값 하나씩 -> Series(index = 열 이름)
# fillna(그 Series) : 열 이름이 같은 곳끼리 짝지어, 각 열의 빈칸을 "그 열의" 중앙값으로 채움
# 왜 평균 대신 중앙값? 평균은 극단값 하나에 끌려가지만 중앙값은 안 흔들림
#   (2.0 2.1 2.2 2.3 8.0 -> 평균 3.32 / 중앙값 2.2). 이상치가 섞인 센서 데이터엔 중앙값이 안전.
# ★ 주의: 결측이 25% 쯤 되는 열(sensor_05·11·17)은 같은 값이 70여 개 들어가서
#   분포 가운데에 막대 하나가 솟음 -> 채우기 전후 히스토그램을 비교해 보면 보임 (17단원 "시각화로 검증")

print(df_clean.isna().sum().sum())  # 0  <- 검증
print(df.shape[1], "->", df_clean.shape[1])  # 22 -> 19

# ● 이상치 - 오류인가 신호인가? 바로 지우지 말고 먼저 판단!
#              측정 오류              진짜 신호
#   원인       센서 오작동            설비 이상
#   처리       제거·보정              ★ 보존·주목
#   예시       접촉 불량 스파이크      고장 전 진동 급증
#   예지보전에서는 이상치가 곧 고장 신호인 경우가 많음 -> 판단 없이 지우면 결정적 정보 손실
#
# ----------------------------------------------------
# 실습 4. IQR 이상치 탐색과 정제 완료
# ----------------------------------------------------
v = df_clean["sensor_07"]
Q1, Q3 = v.quantile(0.25), v.quantile(0.75)
IQR = Q3 - Q1
low, high = Q1 - 1.5 * IQR, Q3 + 1.5 * IQR
n_out = int(((v < low) | (v > high)).sum())
print(round(low, 2), round(high, 2), n_out)  # 14.68 27.35 6
# 여기서는 개수만 세고 지우지 않음 (오류인지 신호인지 아직 모르니까)
# [더 알아보기] quantile(0.25) 는 정확히 25% 자리에 값이 없으면 앞뒤 두 값 사이를
#   직선으로 나눠 계산(interpolation='linear', 기본). 그래서 Q1 이 실제 데이터에 없는 값일 수 있음.
#   출처: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.quantile.html
# 1.5 배 기준은 튜키(Tukey)의 박스플롯 정의에서 온 관례 -> 18단원 boxplot 의 점과 같은 기준
# 이상치 행을 직접 보고 판정과 겹치는지 확인해 보기 (신호인지 판단하는 첫걸음)
print(df_clean[(v < low) | (v > high)][["측정시각", "sensor_07", "판정"]])

print(df_clean.duplicated().sum())  # 2  <- 완전히 똑같은 줄
df_final = df_clean.drop_duplicates()
print(len(df_clean), "->", len(df_final))  # 302 -> 300
# [더 알아보기] duplicated() 는 "모든 열" 값이 앞의 어떤 행과 똑같은 행에 True.
#   drop_duplicates() 는 기본 keep='first' -> 같은 행들 중 "첫 번째"만 남기고 나머지 삭제.
#   keep='last'(마지막만 남김), keep=False(중복된 행 전부 삭제), subset=['열'](특정 열만 비교) 도 가능.
#   출처: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.drop_duplicates.html
# 중복이 있으면 그 행이 두 번 세어져 평균·개수 같은 통계가 왜곡됨

CLEAN = os.path.join(OUT, "secom_정제완료.csv")
df_final.to_csv(CLEAN, index=False, encoding="utf-8-sig")  # 결과물 ① 저장
# index=False : 0,1,2... 행 번호를 파일에 쓰지 않음 (쓰면 다시 읽을 때 'Unnamed: 0' 열이 생김)
# encoding="utf-8-sig" : 엑셀로 열어도 한글이 안 깨지게 BOM 을 붙여 저장
print("저장:", os.path.exists(CLEAN))

# ====================================================
# PART 03. 통계·시각화·리포트
# ====================================================
# ● 통계 = 수학이 아니라 "데이터 성격 읽기"
#   평균 ≈ 중앙값 -> 고른 분포 / 크게 다르면 -> 치우친 분포 (꼬리 쪽으로 평균이 끌려감)
#
# ----------------------------------------------------
# 실습 5. 기초·그룹 통계
# ----------------------------------------------------
df = pd.read_csv(CLEAN, encoding="utf-8-sig")  # 정제본을 다시 불러와 이어가기
s = df["sensor_05"]
print(round(s.mean(), 2), round(s.median(), 2), round(s.std(), 2))
# -> 평균과 중앙값 차이가 큰지 작은지 보고 치우침 판단
#    평균 > 중앙값 : 오른쪽(큰 값) 꼬리가 김 / 평균 < 중앙값 : 왼쪽(작은 값) 꼬리가 김
# [참고] pandas .std() 는 표본 표준편차(n-1 로 나눔)가 기본. numpy np.std() 는 n 으로 나눔.

print(df.groupby("판정")["sensor_01"].agg(["mean", "std"]).round(2))
# agg([...]) : 한 번에 여러 통계를 계산해 열로 나란히 (mean, std, min, max, count ...)
# -> 통과(-1)와 불량(1)의 평균 차이. 단, 불량은 표본이 적어 우연에 흔들림을 기억

# ● 상관은 인과가 아니다 - 숨은 제3의 요인(여름)이 둘 다 움직였을 수도
#   강한 상관 = 흥미로운 "단서". 원인은 추가 실험·도메인 지식으로 따로 확인
#
# ----------------------------------------------------
# 실습 6. 상관 분석 - 판정과 관련 큰 센서 찾기
# ----------------------------------------------------
num_cols = df.select_dtypes(include="number").columns  # 숫자 열만 (측정시각 제외)
corr = df[num_cols].corr()
top = corr["판정"].drop("판정").abs().sort_values(ascending=False)  # 자기 자신(1.0)은 빼고
print(top.head())  # 판정과 상관이 큰 센서 순위 (상관 ≠ 인과)
# 하나씩 풀어 보면
#   corr["판정"]   : 상관행렬에서 '판정' 열 = 각 센서와 판정의 상관계수
#   .drop("판정")  : 판정-판정(항상 1.0) 칸 제거
#   .abs()         : 절댓값 -> 음의 관계(-0.3)도 강도로는 0.3 이니 함께 순위에 올림
#   .sort_values(ascending=False) : 큰 순서
# [더 알아보기] 판정은 -1/1 두 값뿐이라, 여기서 상관은 "불량일 때 그 센서가 높아지는(낮아지는)
#   경향이 얼마나 뚜렷한가"를 뜻함. 부호가 +면 불량(1) 쪽에서 센서값이 큰 편.
#   .corr() 기본은 피어슨 상관 (18단원 PART 2-2 설명 참고).
#   출처: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.corr.html
# ★ 불량이 20개뿐이라 상관값은 우연에 흔들릴 수 있음 -> "단서"로만 쓰기

# ● 목적별 차트 - 예쁜 그래프보다 "맞는" 그래프
#   값의 분포 -> histplot / 이상치 범위 -> boxplot / 두 값 관계 -> scatterplot / 여러 상관 -> heatmap
#
# ----------------------------------------------------
# 실습 7. 분포·이상치·상관 시각화
# ----------------------------------------------------
sns.histplot(df["sensor_07"], kde=True)
plt.title("sensor_07 분포")
plt.show()

sns.boxplot(x=df["sensor_07"])  # x 에 넣으면 가로 박스플롯
plt.title("sensor_07 이상치")
plt.show()

plt.figure(figsize=(10, 8))
sns.heatmap(corr, cmap="coolwarm", center=0)  # 열이 많아 annot 은 생략 (숫자가 겹침)
plt.title("센서 상관 heatmap")
plt.savefig(os.path.join(OUT, "secom_heatmap.png"), dpi=150, bbox_inches="tight")
plt.show()

# ● 분석 리포트 4단 구조
#   1. 개요   : 데이터 크기·목적
#   2. 전처리 : 무엇을 얼마나 "왜" 처리했나 (근거 한 줄)
#   3. 발견   : 구체적 센서 이름·숫자로 ("일부 센서가..." X / "sensor_09 상관 0.xx" O)
#   4. 결론   : ★ 데이터 사실 + 다음 행동
#      사실만: "sensor_09가 불량과 상관이 높음"           -> 그냥 보고서
#      +행동 : "sensor_09를 우선 점검 대상으로"            -> 의사결정을 돕는 제안
#
# 아래는 위에서 계산한 값으로 리포트 뼈대를 자동으로 채워 보는 예시.
# 출력된 문장을 보고 "의미"와 "행동"은 직접 다듬어 보세요.
best = top.index[0]
print(f"""
===== SECOM(열처리 공정) 분석 리포트 =====
1. 개요   : 공정 센서 데이터 {len(df)}행 x {df.shape[1]}열, 판정(통과/불량)과 관련된 센서 찾기
2. 전처리 : 결측 30% 초과 열 {drop_cols} 제거 -> 나머지 중앙값 대체 -> 중복 2행 제거
            sensor_07 은 IQR 기준 이상치 {n_out}개 확인(삭제하지 않고 보존)
3. 발견   : 판정과 상관 절댓값 1위 {best} ({corr.loc[best, '판정']:.2f})
4. 결론   : {best} 를 우선 점검 대상으로 지정, 이상치·불량이 겹치는 시점 모니터링
""")

# ====================================================
# PART 04. 새 데이터 반복 적용 - AI4I (밀링머신)
# ====================================================
# 뼈대(7단계)는 같고, 데이터 성격에 따라 단계별 "비중"만 달라짐
#            SECOM            AI4I
#   설비     반도체/열처리 공정 밀링머신(금속 깎는 공작기계)
#   컬럼     많음(22)          적음(8), 이름이 분명(공구마모·토크)
#   결측     많음              없음 -> 전처리 가벼움
#   그룹     판정(통과/불량)    제품타입(L/M/H)
#   고장여부 0/1 의 평균 = 고장 비율
#
# ----------------------------------------------------
# 실습 8. AI4I 에 같은 흐름 반복 - 진단 -> 그룹 -> 상관
# ----------------------------------------------------
ai = pd.read_csv(dp("19_ai4i_샘플.csv"), encoding="utf-8-sig")
print(ai.shape, ai.isna().sum().sum())  # (800, 8) 0
print(ai["제품타입"].value_counts().to_dict())  # {'L': 410, 'M': 229, 'H': 161}
print(ai.groupby("제품타입")["고장여부"].mean().round(3))  # H 0.075 / L 0.054 / M 0.061
# 왜 평균이 고장 "비율"? 고장여부는 0(정상)/1(고장) -> 평균 = 1 의 개수 / 전체 개수
#   예) 0,0,1,0 의 평균 = 1/4 = 0.25 = 25% 고장. H 타입은 0.075 = 7.5%

nc = ai.select_dtypes(include="number").columns.drop("UID")  # UID 는 번호일 뿐이라 제외
ai_corr = ai[nc].corr()
print(ai_corr["고장여부"].abs().sort_values(ascending=False).round(3).head(3))
# 고장여부 1.0 / 공구마모_min 0.22 / 토크_Nm 0.093

# ● AI4I 전처리 - 결측이 없으니 IQR·중복 위주 (SECOM 과 같은 코드)
t = ai["토크_Nm"]
q1, q3 = t.quantile(0.25), t.quantile(0.75)
lo, hi = q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1)
out = ai[(t < lo) | (t > hi)]
print("토크 이상치", len(out), "개 / 그중 고장", int(out["고장여부"].sum()), "개")
# -> 이상치가 고장과 관련 있는지 따져 보고 지울지 판단 (무조건 지우지 않기)
print("중복", ai.duplicated().sum())
print(ai.dtypes)  # 제품타입은 object -> 평균 계산에서 자동으로 빠짐

# ● AI4I 시각화 - 열이 적어서 heatmap 에 annot 숫자까지
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
sns.barplot(data=ai, x="제품타입", y="고장여부", hue="제품타입", palette="Set2", legend=False, ax=axes[0])
axes[0].set_title("제품타입별 고장 비율")  # 0/1 평균 = 비율
sns.heatmap(ai_corr, annot=True, fmt=".2f", cmap="coolwarm", center=0, ax=axes[1])
axes[1].set_title("AI4I 측정값 상관")
plt.tight_layout()
plt.savefig(os.path.join(OUT, "ai4i_리포트.png"), dpi=150, bbox_inches="tight")
plt.show()

# ● AI4I 리포트도 같은 4단 구조
#   개요 800행 8열, 결측 0 / 전처리 IQR·중복 점검 / 발견 H 타입 고장률 최고, 공구마모와 상관 최상위
#   결론 "공구마모가 일정 수준을 넘으면 교체하도록 점검 주기 정하기"
#
# ● 두 데이터, 무엇이 같고 달랐나
#   같았던 것: 7단계 흐름 · 전처리 절차 · 그룹 비교 방식 · 리포트 4단 구조   (뼈대)
#   달랐던 것: 결측 비중 · 그룹 기준(판정 vs 타입) · 담긴 내용              (살)
