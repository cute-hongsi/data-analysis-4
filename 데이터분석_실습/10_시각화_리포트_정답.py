# =====================================================================
#  10단원 확인 문제 - 정답
# =====================================================================
#  먼저 10_시각화_리포트_문제.py 를 스스로 풀어 본 다음에 여세요.
#  이 파일을 실행하면 모든 문제의 정답 결과가 찍히고, 그림 파일이 저장돼요:
#      py 데이터분석_실습/10_시각화_리포트_정답.py
#  그림은 데이터분석_실습/outputs 폴더에 생겨요. VS Code 왼쪽 탐색기에서 png 를 누르면 보여요.
# =====================================================================

import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# 이 파일이 어디서 실행되든 한 칸 위의 data 폴더를 찾아요
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")

# 그림을 저장할 폴더 (데이터분석_실습/outputs). 없으면 만들어요
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs")
os.makedirs(OUT, exist_ok=True)

# 한글 글꼴 (윈도우의 맑은 고딕) + 음수 빼기 기호가 네모로 깨지지 않게
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False

df = pd.read_csv(os.path.join(DATA, "18_열처리.csv"), encoding="utf-8-sig")
lines = ["주간", "야간", "특근"]


# ---------------------------------------------------------------------
# 문제 1. 결과 예측하기 - bins 가 바뀌면 개수가 어떻게 바뀌나
# ---------------------------------------------------------------------
print("[문제 1]")
small = [10, 11, 11, 12, 12, 12, 13, 20]
counts, edges = np.histogram(small, bins=2)
print(counts.tolist())
print(edges.tolist())
counts5, edges5 = np.histogram(small, bins=5)
print(counts5.tolist())
# 해설
#   bins=2 : 10 ~ 20 을 두 칸으로 자르면 칸 폭이 5 라서 경계가 10, 15, 20 이에요.
#            10~15 칸에 7개, 15~20 칸에 20 하나 -> [7, 1]
#   bins=5 : 칸 폭이 2 라서 경계가 10, 12, 14, 16, 18, 20 이에요.
#            10~12 칸 = 10, 11, 11 (3개). 12 는 "12 부터" 인 다음 칸으로 가요.
#            12~14 칸 = 12, 12, 12, 13 (4개). 그다음 두 칸은 비고, 마지막 칸에 20.
#            -> [3, 4, 0, 0, 1]
#   칸 경계에 딱 걸린 값은 오른쪽 칸으로 가요. 단, 맨 마지막 경계(20)는 마지막 칸에 들어가요.


# ---------------------------------------------------------------------
# 문제 2. 결과 예측하기 - 다섯 숫자와 튀는 값
# ---------------------------------------------------------------------
print("[문제 2]")
s = pd.Series([2, 4, 4, 5, 5, 6, 7, 8, 30])
print(s.quantile(0.25), s.quantile(0.50), s.quantile(0.75))
print(round(s.mean(), 2))
iqr = s.quantile(0.75) - s.quantile(0.25)
print(s[s > s.quantile(0.75) + 1.5 * iqr].tolist())
# 해설
#   값이 9개라 작은 순서로 0번~8번이에요. 25% 자리 = 2번 값 4, 50% = 4번 값 5, 75% = 6번 값 7.
#   평균은 71 / 9 = 7.89 예요. 30 하나가 평균을 끌어올려서 중앙값(5)보다 커졌어요.
#   IQR = 7 - 4 = 3, 위 한계 = 7 + 1.5 x 3 = 11.5. 이걸 넘는 값은 30 하나뿐이에요.
#   그래서 박스플롯을 그리면 30 만 점으로 찍히고, 위 수염은 한계 안의 가장 큰 값 8 에서 멈춰요.


# ---------------------------------------------------------------------
# 문제 3. 세정기 히스토그램 - 숫자로 먼저, 그다음 그림
# ---------------------------------------------------------------------
print("[문제 3]")
wash = df["세정기"]
counts_w, edges_w = np.histogram(wash, bins=8)
print("개수:", counts_w.tolist())
print("칸 폭:", round(float(edges_w[1] - edges_w[0]), 3))
print("합계:", int(counts_w.sum()))

plt.figure(figsize=(7, 4))
plt.hist(wash, bins=8, edgecolor="white")
plt.title("세정기 분포 (bins=8)")
plt.xlabel("세정기")
plt.ylabel("줄 수(개)")
plt.tight_layout()
path = os.path.join(OUT, "10_p3_세정기.png")
plt.savefig(path)
plt.close()
print("저장:", os.path.basename(path), os.path.exists(path))
# 해설: np.histogram 은 그림 없이 숫자만, plt.hist 는 같은 계산을 하고 그림까지 그려요.
#       합계가 297 이면 한 줄도 빠짐없이 어느 칸엔가 들어간 거예요.
#       그림의 막대 8개 높이는 "개수:" 목록과 왼쪽부터 하나씩 같아요.


# ---------------------------------------------------------------------
# 문제 4. CP값 박스플롯 - 다섯 숫자를 손으로
# ---------------------------------------------------------------------
print("[문제 4]")
cp = df["CP값"]
q1 = cp.quantile(0.25)
q2 = cp.quantile(0.50)
q3 = cp.quantile(0.75)
iqr = q3 - q1
lo = q1 - 1.5 * iqr
hi = q3 + 1.5 * iqr
print("Q1 =", round(q1, 3), "/ 중앙값 =", round(q2, 3), "/ Q3 =", round(q3, 3))
print("한계:", round(lo, 3), "~", round(hi, 3))
out = df[(cp < lo) | (cp > hi)]
print("점으로 찍힐 줄:", len(out), "개")
print("그 줄들의 판정:", out["판정"].value_counts().to_dict())

plt.figure(figsize=(4, 5))
plt.boxplot([cp.values], patch_artist=True)
plt.xticks([1], ["CP값"])
plt.title("CP값 박스플롯")
plt.grid(True, alpha=0.3)
plt.tight_layout()
path = os.path.join(OUT, "10_p4_CP값_박스플롯.png")
plt.savefig(path)
plt.close()
print("저장:", os.path.basename(path), os.path.exists(path))
# 해설
#   네모(Q1~Q3)가 0.449 ~ 0.451 로 아주 납작해요. 값이 0.45 근처에 아주 좁게 몰려 있어서
#   한계도 0.446 ~ 0.454 로 좁고, 조금만 벗어나도 점으로 찍혀요. 그래서 점이 28개나 돼요.
#   그런데 그 28줄 중 23줄은 판정이 '정상' 이에요. 점으로 찍혔다고 불량이 아니라
#   "살펴볼 줄" 이라는 뜻이에요. (이상 12줄 중 5줄이 여기 섞여 있는 건 따로 볼 만한 사실이에요.)
#   조건 두 개는 꼭 소괄호로 감싸요: (cp < lo) | (cp > hi)


# ---------------------------------------------------------------------
# 문제 5. 라인별 CP값 - 평균 막대와 박스플롯을 나란히
# ---------------------------------------------------------------------
print("[문제 5]")
cp_mean = df.groupby("라인")["CP값"].mean().reindex(lines)
cp_std = df.groupby("라인")["CP값"].std().reindex(lines)
print("평균:", cp_mean.round(4).to_dict())
print("표준편차:", cp_std.round(4).to_dict())
print("표준편차 최대/최소:", round(float(cp_std.max() / cp_std.min()), 1), "배")

fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].bar(lines, cp_mean.values, yerr=cp_std.values, capsize=8, ecolor="black")
axes[0].set_title("라인별 CP값 평균 (수염은 표준편차)")
axes[0].set_ylabel("CP값")
axes[0].set_ylim(0, 0.6)
묶음들 = []
for name in lines:
    묶음들.append(df[df["라인"] == name]["CP값"].values)    # 그 라인의 CP값만
axes[1].boxplot(묶음들, patch_artist=True)
# ↑ 위 코드를 한 줄로 줄이면 (실습 파일에서는 이렇게 써요):
# axes[1].boxplot([df[df["라인"] == name]["CP값"].values for name in lines], patch_artist=True)
# [한 줄로 바꾸는 순서]
#   ① .append( ) 괄호 안에 있던 것을 맨 앞에   → df[df["라인"] == name]["CP값"].values
#   ② for 줄을 콜론(:) 빼고 그 뒤에           → for name in lines
#   ③ 전체를 대괄호 [ ] 로 감싸요             → [df[df["라인"] == name]["CP값"].values for name in lines]
#   빈 리스트를 만드는 줄(묶음들 = [])과 .append( ) 는 [ ] 가 대신 해 줘요.
#   마지막으로 axes[1].boxplot(묶음들, patch_artist=True) 에서 묶음들 자리에 그 [ ... ] 를 그대로 넣으면 원래 한 줄이 돼요.
axes[1].set_xticks([1, 2, 3], lines)
axes[1].set_title("라인별 CP값 박스플롯")
axes[1].set_ylabel("CP값")
fig.suptitle("CP값 - 평균 막대와 박스플롯")
fig.tight_layout()
path = os.path.join(OUT, "10_p5_라인별_CP값.png")
fig.savefig(path)
plt.close(fig)
print("저장:", os.path.basename(path), os.path.exists(path))
# 해설
#   평균은 0.4515 · 0.4498 · 0.4491 로 거의 같아서, 왼쪽 평균 막대 셋은 높이가 똑같아 보여요.
#   수염(표준편차)은 주간만 조금 길고 야간 · 특근은 아주 짧아요. 왜 주간만 긴지는 막대로는 몰라요.
#   오른쪽 박스플롯에서는 주간 위쪽에 0.607 점이, 특근 아래쪽에 0.40 점이 멀리 떨어져 찍혀요.
#   표준편차는 주간이 야간의 6.5배예요. 평균 막대만 보고 "세 라인이 같다" 고 하면 틀려요(함정 2).
#   표준편차는 튀는 값 하나(주간의 0.607)에도 크게 커져요. 그래서 박스플롯으로 같이 봐요.
#   칸에 그릴 때는 set_ 이 붙어요: axes[1].set_xticks, axes[0].set_title


# ---------------------------------------------------------------------
# 문제 6. 판정별 제어출력 - 개수로 겹치기 vs 밀도로 겹치기
# ---------------------------------------------------------------------
print("[문제 6]")
normal = df[df["판정"] == "정상"]["제어출력"]
bad = df[df["판정"] == "이상"]["제어출력"]
print("중앙값 - 정상:", normal.median(), "/ 이상:", bad.median())
print("가장 높은 막대(개수) - 정상:", int(np.histogram(normal, bins=10)[0].max()),
      "/ 이상:", int(np.histogram(bad, bins=10)[0].max()))
print("가장 높은 막대(밀도) - 정상:", round(float(np.histogram(normal, bins=10, density=True)[0].max()), 3),
      "/ 이상:", round(float(np.histogram(bad, bins=10, density=True)[0].max()), 3))

fig, axes = plt.subplots(1, 2, figsize=(11, 4))
axes[0].hist(normal, bins=10, alpha=0.6, label="정상 285줄")
axes[0].hist(bad, bins=10, alpha=0.6, label="이상 12줄")
axes[0].set_title("개수로 겹치기")
axes[0].set_xlabel("제어출력(%)")
axes[0].set_ylabel("줄 수(개)")
axes[0].legend()
axes[1].hist(normal, bins=10, density=True, alpha=0.6, label="정상 285줄")
axes[1].hist(bad, bins=10, density=True, alpha=0.6, label="이상 12줄")
axes[1].set_title("밀도로 겹치기")
axes[1].set_xlabel("제어출력(%)")
axes[1].set_ylabel("밀도")
axes[1].legend()
fig.suptitle("판정별 제어출력 분포")
fig.tight_layout()
path = os.path.join(OUT, "10_p6_판정별_제어출력.png")
fig.savefig(path)
plt.close(fig)
print("저장:", os.path.basename(path), os.path.exists(path))
# 해설
#   개수로 겹치면 정상 막대가 86 까지 솟고 이상은 많아야 9 라서, 이상 막대가 작게 보여요.
#   밀도로 바꾸면 두 무리 모두 넓이 합이 1 이 돼서 모양을 비교할 수 있어요.
#   이상 12줄은 오른쪽 끝(제어출력 100 근처)에 높이 솟고, 왼쪽 끝(0 근처)에도 조금 있어요.
#   중앙값 99.2 가 "이상 줄은 출력이 거의 100% 까지 갔다" 를 숫자로 보여 줘요.
#   bins=10 은 각 무리의 최소~최대를 10칸으로 자르기 때문에 두 무리의 칸 폭이 서로 달라요.
#   그래도 밀도는 칸 폭으로 나눈 값이라 비교할 수 있어요.


# ---------------------------------------------------------------------
# 문제 7. 이상 12줄을 빼면 상관계수가 어떻게 되나
# ---------------------------------------------------------------------
print("[문제 7]")
ok = df[df["판정"] == "정상"]
r_all = df["소입로온도"].corr(df["제어출력"])
r_ok = ok["소입로온도"].corr(ok["제어출력"])
print("전체 297줄:", round(r_all, 3))
print("정상 285줄:", round(r_ok, 3))

fig, axes = plt.subplots(1, 2, figsize=(11, 4), sharex=True, sharey=True)
axes[0].scatter(df["소입로온도"], df["제어출력"], s=14, alpha=0.4)
axes[0].set_title("전체 297줄 / 상관 " + format(r_all, ".3f"))
axes[1].scatter(ok["소입로온도"], ok["제어출력"], s=14, alpha=0.4, color="tab:green")
axes[1].set_title("정상 285줄 / 상관 " + format(r_ok, ".3f"))
for ax in axes:
    ax.set_xlabel("소입로온도(℃)")
    ax.set_ylabel("제어출력(%)")
fig.suptitle("이상 12줄을 빼고 다시 잰 상관")
fig.tight_layout()
path = os.path.join(OUT, "10_p7_상관_비교.png")
fig.savefig(path)
plt.close(fig)
print("저장:", os.path.basename(path), os.path.exists(path))
# 해설
#   이상 12줄은 산점도의 두 구석(온도 낮고 출력 100 / 온도 높고 출력 0)에 있어요.
#   "이 12줄 때문에 상관이 센 것 아닐까?" 가 궁금해서 빼고 다시 쟀어요.
#   결과는 -0.736 -> -0.705 로 조금만 약해졌어요. 정상 285줄 안에서도
#   "온도가 높으면 출력이 낮다" 는 관계가 그대로 있다는 뜻이에요.
#   이렇게 "빼고 다시 재 보기" 는 끝 점 몇 개가 결론을 만들고 있는지 확인하는 방법이에요.
#   sharex=True, sharey=True 로 두 칸의 자를 맞췄어요. 오른쪽 칸에서는 두 구석이 비어 보여요.


# ---------------------------------------------------------------------
# 문제 8. 상관계수 히트맵 두 장 - 전체 vs 정상만 (도전)
# ---------------------------------------------------------------------
print("[문제 8]")
cm_all = df.corr(numeric_only=True)
cm_ok = ok.corr(numeric_only=True)
빠진 = []
for c in df.columns:
    if c not in cm_all.columns:    # 상관표에 없는 열이면
        빠진.append(c)
print("빠진 열:", 빠진)
# ↑ 위 코드를 한 줄로 줄이면 (실습 파일에서는 이렇게 써요):
# print("빠진 열:", [c for c in df.columns if c not in cm_all.columns])
# [한 줄로 바꾸는 순서]
#   ① .append( ) 괄호 안에 있던 것을 맨 앞에   → c
#   ② for 줄을 콜론(:) 빼고 그 뒤에           → for c in df.columns
#   ③ if 줄을 콜론(:) 빼고 맨 뒤에            → if c not in cm_all.columns
#   ④ 전체를 대괄호 [ ] 로 감싸요             → [c for c in df.columns if c not in cm_all.columns]
#   빈 리스트를 만드는 줄(빠진 = [])과 .append( ) 는 [ ] 가 대신 해 줘요.
#   마지막으로 print("빠진 열:", 빠진) 에서 빠진 자리에 그 [ ... ] 를 그대로 넣으면 원래 한 줄이 돼요.
print("전체 표 크기:", cm_all.shape, "/ 정상 표 크기:", cm_ok.shape)
print("소입로온도-제어출력 칸 - 전체:", format(cm_all.loc["소입로온도", "제어출력"], ".2f"),
      "/ 정상:", format(cm_ok.loc["소입로온도", "제어출력"], ".2f"))

fig, axes = plt.subplots(1, 2, figsize=(13, 5))
for ax, cm, name in ((axes[0], cm_all, "전체 297줄"), (axes[1], cm_ok, "정상 285줄")):
    im = ax.imshow(cm.values, cmap="coolwarm", vmin=-1, vmax=1)
    ax.set_xticks(range(len(cm.columns)), list(cm.columns), rotation=30, ha="right")
    ax.set_yticks(range(len(cm.index)), list(cm.index))
    for i in range(len(cm.index)):
        for j in range(len(cm.columns)):
            ax.text(j, i, format(cm.iloc[i, j], ".2f"), ha="center", va="center", fontsize=9)
    ax.set_title(name)
    fig.colorbar(im, ax=ax)
fig.suptitle("센서 다섯 열의 상관계수 - 전체 vs 정상만")
fig.tight_layout()
path = os.path.join(OUT, "10_p8_히트맵_비교.png")
fig.savefig(path)
plt.close(fig)
print("저장:", os.path.basename(path), os.path.exists(path))
# 해설
#   numeric_only=True 는 글자 열(라인 · 판정)을 말없이 빼요. 그래서 빠진 열을 꼭 찍어 봐요(함정 3).
#   두 히트맵 모두 vmin=-1, vmax=1 로 같은 자를 썼어요. 그래서 색을 그대로 비교할 수 있어요.
#   소입로온도-제어출력 칸은 양쪽 다 파랑(-0.74 와 -0.70)이고 진하기도 거의 같아요.
#   나머지 칸은 양쪽 다 거의 흰색이에요. 이상 12줄을 빼도 센 짝은 그대로 하나뿐이에요.
#   format(값, ".2f") 는 -0.7 도 '-0.70' 처럼 소수 둘째 자리까지 맞춰 적어 줘요.
#   ax.text(j, i, ...) 는 x 자리에 j(칸 번호), y 자리에 i(줄 번호)예요. 순서를 바꾸지 마세요.
