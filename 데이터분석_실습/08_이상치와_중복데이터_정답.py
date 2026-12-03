# =====================================================================
#  08단원 확인 문제 - 정답
# =====================================================================
#  먼저 08_이상치와_중복데이터_문제.py 를 스스로 풀어 본 다음에 여세요.
#  이 파일을 실행하면 모든 문제의 정답 결과가 찍혀요:
#      py 데이터분석_실습/08_이상치와_중복데이터_정답.py
#  문제 8 은 데이터분석_실습/outputs/ 폴더에 CSV 파일 하나를 만들어요.
# =====================================================================

import os
import pandas as pd

# 이 파일이 어디서 실행되든 한 칸 위의 data 폴더를 찾아요
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs")

cast = pd.read_csv(os.path.join(DATA, "16_diecasting.csv"), encoding="utf-8-sig")
weld = pd.read_csv(os.path.join(DATA, "16_welding.csv"), encoding="utf-8-sig")
MEAS = ["실린더압력", "주조압력", "사이클타임", "비스킷두께", "형체력"]
WELD_MEAS = ["용접전압", "용접전류", "통전전압", "통전전류", "가압력"]


# ---------------------------------------------------------------------
# 문제 1. 결과 예측하기 - 사분위수와 경계
# ---------------------------------------------------------------------
print("[문제 1]")
nums = pd.Series([10, 12, 13, 13, 14, 15, 17, 40])
q1 = nums.quantile(0.25)
q3 = nums.quantile(0.75)
iqr = q3 - q1
print("Q1:", q1, "/ Q3:", q3, "/ IQR:", iqr)
print("경계:", q1 - 1.5 * iqr, "~", q3 + 1.5 * iqr)
print("경계 밖:", nums[(nums < q1 - 1.5 * iqr) | (nums > q3 + 1.5 * iqr)].tolist())
# 해설
#   값이 8개라서 자리 계산은 (8 - 1) x 비율 이에요. 번호는 0부터 세요.
#   Q1 자리 = 7 x 0.25 = 1.75  -> 1번(12)과 2번(13) 사이 0.75 지점 -> 12 + 0.75 x 1 = 12.75
#   Q3 자리 = 7 x 0.75 = 5.25  -> 5번(15)과 6번(17) 사이 0.25 지점 -> 15 + 0.25 x 2 = 15.5
#   IQR = 15.5 - 12.75 = 2.75, 1.5배는 4.125
#   경계 = 12.75 - 4.125 = 8.625  ~  15.5 + 4.125 = 19.625  -> 40 하나만 밖이에요.
#   12.75 는 데이터에 없는 숫자예요. 사분위수는 "자리" 로 계산한 값이라서 그래요.


# ---------------------------------------------------------------------
# 문제 2. 결과 예측하기 - duplicated
# ---------------------------------------------------------------------
print("[문제 2]")
log = pd.DataFrame({
    "코드": ["A", "B", "A", "C", "B"],
    "무게": [5.0, 6.0, 5.0, 7.0, 6.5],
})
print(log.duplicated().tolist())
print(log.duplicated(keep=False).tolist())
print(log.duplicated(subset=["코드"]).tolist())
print(log.drop_duplicates().shape)
# 해설
#   duplicated()            두 열이 모두 같은 줄만 봐요. 0번과 2번(A, 5.0)이 같아서
#                           두 번째인 2번만 True 예요. 4번(B, 6.5)은 1번(B, 6.0)과 무게가 달라요.
#   keep=False              짝을 모두 True 로 -> 0번과 2번
#   subset=["코드"]          코드만 같으면 같은 줄로 봐요. 2번(A)과 4번(B)이 "또 나왔네" 예요.
#   drop_duplicates()       완전 중복 1줄을 지워서 5줄 -> 4줄. 열은 2개 그대로예요.


# ---------------------------------------------------------------------
# 문제 3. 비스킷두께의 경계와 경계 밖 줄
# ---------------------------------------------------------------------
print("[문제 3]")
bis = cast["비스킷두께"]
b_q1 = bis.quantile(0.25)
b_q3 = bis.quantile(0.75)
b_iqr = b_q3 - b_q1
b_low = b_q1 - 1.5 * b_iqr
b_high = b_q3 + 1.5 * b_iqr
b_far = (bis < b_low) | (bis > b_high)
print("Q1:", b_q1, "/ Q3:", b_q3, "/ IQR:", b_iqr)
print("경계:", b_low, "~", b_high)
print("경계 밖:", int(b_far.sum()), "줄")
print(cast.loc[b_far, ["샷", "비스킷두께", "상태"]].to_string(index=False))
# 해설
#   quantile 은 빈 칸 14개를 알아서 빼고 188개로 계산해요.
#   cast.loc[b_far, [...]] 는 "b_far 가 True 인 줄에서 이 세 열만" 이에요 (가이드 K3).
#   경계 밖은 샷 198 (27.0) 한 줄이고, 상태는 1(이상)이에요.


# ---------------------------------------------------------------------
# 문제 4. 실린더압력 - 경계 분류 x 상태 교차표
# ---------------------------------------------------------------------
print("[문제 4]")
press = cast["실린더압력"]
p_q1 = press.quantile(0.25)
p_q3 = press.quantile(0.75)
p_iqr = p_q3 - p_q1
p_far = (press < p_q1 - 1.5 * p_iqr) | (press > p_q3 + 1.5 * p_iqr)

p_zone = pd.Series("경계 안", index=cast.index, name="실린더압력분류")
p_zone[press.isna()] = "미측정"
p_zone[p_far] = "경계 밖"
print(p_zone.value_counts().to_dict())
print(pd.crosstab(p_zone, cast["상태"]).to_string())
# 해설
#   덧칠 순서: 전부 "경계 안" -> 빈 칸만 "미측정" -> 경계 밖만 "경계 밖" (가이드 K4).
#   빈 칸은 < > 비교에서 늘 False 라서 p_far 에 안 들어가요. 그래서 세 칸이 겹치지 않아요.
#   실린더압력의 경계 밖 6줄은 전부 상태 1 이에요. 사이클타임(6줄 중 1줄은 상태 0)과 달라요.
#   그래도 "실린더압력이 낮으면 불량" 이라고 말할 수는 없어요. 상태 1 은 20줄인데
#   경계 밖은 그중 6줄뿐이고, 상태 1 을 붙인 기준은 파일에 없어요.


# ---------------------------------------------------------------------
# 문제 5. Z-score 와 IQR 이 다른 답을 낼 때
# ---------------------------------------------------------------------
print("[문제 5]")
z = (bis - bis.mean()) / bis.std()
print("평균:", round(bis.mean(), 2), "/ 표준편차:", round(bis.std(), 2))
print("|Z| > 3 :", bis[z.abs() > 3].tolist())
print("IQR 경계 밖:", bis[b_far].tolist())
print("아래 경계와 똑같은 칸:", int((bis == b_low).sum()), "/ 위 경계와 똑같은 칸:", int((bis == b_high).sum()))
# 해설
#   이번에는 Z-score 가 4개, IQR 이 1개로 Z-score 쪽이 더 많이 잡았어요.
#   비스킷두께에는 6170 같은 엄청 큰 값이 없어서 표준편차(3.66)가 부풀지 않았어요.
#   IQR 쪽은 2.0 과 26.0 이 경계값과 "딱 같아서" 경계 안이에요.
#   (bis < 2.0) 은 2.0 을 포함하지 않아요. < 와 > 는 "같다" 를 넣지 않는 비교예요.
#   정리: 어느 방법이 늘 더 많이 잡는 게 아니에요. 결과가 다르면 값을 직접 꺼내 보세요.


# ---------------------------------------------------------------------
# 문제 6. 실린더압력을 clip 하고 mask 하기
# ---------------------------------------------------------------------
print("[문제 6]")
p_low = p_q1 - 1.5 * p_iqr
p_high = p_q3 + 1.5 * p_iqr
p_clip = press.clip(lower=p_low, upper=p_high)
print("!= 로만 센 바뀐 칸:", int((press != p_clip).sum()))
p_changed = (press != p_clip) & press.notna()
print("빈 칸 빼고 센 바뀐 칸:", int(p_changed.sum()))
print("바뀐 뒤 값:", p_clip[p_changed].tolist())
print("평균:", round(press.mean(), 2), "->", round(p_clip.mean(), 2))
p_mask = press.mask(p_far)
print("mask 뒤 빈 칸:", int(press.isna().sum()), "->", int(p_mask.isna().sum()))
# 해설
#   이번 경계 밖은 전부 아래쪽(108, 113)이라 clip 이 아래 경계 141.875 로 끌어올려요.
#   != 로만 세면 20칸: NaN != NaN 이 True 라서 안 바뀐 빈 칸 14개까지 세어요.
#   & press.notna() 로 빈 칸을 빼면 진짜 바뀐 칸 6개만 남아요 (가이드 K6).
#   clip 뒤에는 108 과 113 이 같은 141.875 가 돼요. 데이터에 없던 값이 6칸 생겼어요.
#   mask 는 경계 밖 6칸을 빈 칸으로 바꿔서 빈 칸이 14 -> 20 이 돼요.


# ---------------------------------------------------------------------
# 문제 7. 중복을 지우면 용접 표 5열의 경계가 어떻게 되나 (도전)
# ---------------------------------------------------------------------
print("[문제 7]")
weld_clean = weld.drop_duplicates(keep="first")
print("줄 수:", len(weld), "->", len(weld_clean))
for c in WELD_MEAS:
    counts = []
    highs = []
    for frame in (weld, weld_clean):
        s = frame[c]
        a = s.quantile(0.25)
        b = s.quantile(0.75)
        hi = b + 1.5 * (b - a)
        lo = a - 1.5 * (b - a)
        counts.append(int(((s < lo) | (s > hi)).sum()))
        highs.append(hi)
    print(c, "위 경계", highs[0], "->", highs[1], "/ 경계 밖", counts[0], "->", counts[1])
# 해설
#   바깥 for 는 열 다섯 개를, 안쪽 for 는 표 두 개(원본, 중복제거)를 돌아요.
#   안쪽이 끝나면 counts 와 highs 에 [원본 값, 중복제거 값] 두 개가 모여요.
#   결과: 통전전류와 가압력은 위 경계가 움직였고, 경계 밖 개수가 바뀐 건 통전전류뿐이에요.
#   중복 3줄 때문에 경계가 움직일지는 미리 알 수 없어요. 그래서 실무에서는
#   "중복 먼저 지우고, 그다음 경계 계산" 순서를 지켜요.


# ---------------------------------------------------------------------
# 문제 8. 줄마다 몇 열에서 걸렸나 + 표시해서 저장 (종합)
# ---------------------------------------------------------------------
print("[문제 8]")
hits = pd.Series(0, index=cast.index)
for c in MEAS:
    s = cast[c]
    a = s.quantile(0.25)
    b = s.quantile(0.75)
    mark = (s < a - 1.5 * (b - a)) | (s > b + 1.5 * (b - a))
    hits = hits + mark.astype(int)
print(hits.value_counts().sort_index().to_dict())

marked = cast.copy()
marked["걸린열수"] = hits
print(pd.crosstab(marked["걸린열수"], marked["상태"]).to_string())
os.makedirs(OUT, exist_ok=True)
marked.to_csv(os.path.join(OUT, "08_주조_후보표시.csv"), index=False, encoding="utf-8-sig")
print("저장한 표:", marked.shape, "/ 원본 열 수:", cast.shape[1])
# 해설
#   mark.astype(int) 는 True -> 1, False -> 0 으로 바꿔요. 그걸 열마다 더하면
#   "이 줄이 몇 개 열에서 경계 밖이었나" 가 돼요. (total = total + x 쌓아 가기 모양)
#   0열 192줄, 1열 7줄, 2열 3줄 -> 칸으로 세면 7 + 3 x 2 = 13칸, 줄로 세면 10줄이에요.
#   교차표를 보면 두 열에서 걸린 3줄은 전부 상태 1 이에요. 한 열만 걸린 7줄 중 1줄은 상태 0 이에요.
#   marked 는 cast.copy() 로 만든 사본이라 원본 cast 는 7열 그대로예요 (가이드 K6).
#   값은 한 칸도 안 바꾸고 표시 열만 붙였어요. 이게 처리 ①(표시만)이에요.
