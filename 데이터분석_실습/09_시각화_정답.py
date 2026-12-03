# =====================================================================
#  09단원 확인 문제 - 정답
# =====================================================================
#  먼저 09_시각화_문제.py 를 스스로 풀어 본 다음에 여세요.
#  이 파일을 실행하면 모든 문제의 정답 결과가 찍히고, 그림 파일이 생겨요:
#      py 데이터분석_실습/09_시각화_정답.py
#  그림은 데이터분석_실습/outputs/ 폴더에 생겨요. VS Code 왼쪽 탐색기에서 png 를 클릭하면 보여요.
# =====================================================================

import os

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib import font_manager

# 이 파일이 어디서 실행되든 한 칸 위의 data 폴더를 찾아요
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")

# 그림을 저장할 폴더 (이 파일 옆의 outputs). 이미 있어도 오류가 안 나게 exist_ok=True
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs")
os.makedirs(OUT, exist_ok=True)

# 한글 글꼴 - 후보 중 이 컴퓨터에 있는 첫 번째를 써요 (윈도우는 Malgun Gothic)
for font_name in ("Malgun Gothic", "AppleGothic", "NanumGothic"):
    if font_name in {f.name for f in font_manager.fontManager.ttflist}:
        plt.rcParams["font.family"] = font_name
        break
plt.rcParams["axes.unicode_minus"] = False

df = pd.read_csv(os.path.join(DATA, "17_열처리.csv"), encoding="utf-8-sig")
proc = pd.read_csv(os.path.join(DATA, "17_열처리_공정.csv"), encoding="utf-8-sig")


# ---------------------------------------------------------------------
# 문제 1. 결과 예측하기 - x 를 안 주면?
# ---------------------------------------------------------------------
print("[문제 1]")
y = [860, 855, 865, 865]
plt.plot(y, marker="o")
xs = plt.gca().get_lines()[0].get_xdata()
x값들 = []
for v in xs:
    x값들.append(int(v))
print("x 자리:", x값들)
# ↑ 위 코드를 한 줄로 줄이면 (실습 파일에서는 이렇게 써요):
# print("x 자리:", [int(v) for v in xs])
# [한 줄로 바꾸는 순서]
#   ① .append( ) 괄호 안에 있던 것을 맨 앞에   → int(v)
#   ② for 줄을 콜론(:) 빼고 그 뒤에           → for v in xs
#   ③ 전체를 대괄호 [ ] 로 감싸요             → [int(v) for v in xs]
#   빈 리스트를 만드는 줄(x값들 = [])과 .append( ) 는 [ ] 가 대신 해 줘요.
#   마지막으로 print("x 자리:", x값들) 에서 x값들 자리에 그 [ ... ] 를 그대로 넣으면 원래 한 줄이 돼요.
# (int()/float()로 감싸는 이유: NumPy 숫자를 보통 숫자로 바꿔서 깔끔하게 찍으려고)
print("점 개수:", len(xs))
plt.savefig(os.path.join(OUT, "p1_예측.png"))
plt.close()
print("저장: outputs/p1_예측.png /", os.path.exists(os.path.join(OUT, "p1_예측.png")))
# 해설
#   plot 에 목록을 하나만 주면 그건 y(높이)로 쓰이고, x 는 0, 1, 2, 3 이 자동으로 붙어요.
#   파이썬이 리스트 번호를 0 부터 세는 것과 같아요. 그래서 1 이 아니라 0 부터예요.
#   점은 값 개수만큼 4개. 860 -> 855 로 내려갔다가 865 로 올라가고, 마지막 두 값이 같아서
#   맨 끝은 평평한 선이에요.


# ---------------------------------------------------------------------
# 문제 2. 선 그래프에 평균 기준선 긋기
# ---------------------------------------------------------------------
print("[문제 2]")
lot_b = df[df["배치"] == "로트B"]
b_mean = lot_b["온도"].mean()

plt.figure(figsize=(10, 4))                                           # 펴고
plt.plot(lot_b["측정시각"], lot_b["온도"], marker="o", label="로트B 온도")  # 그리고
plt.axhline(y=b_mean, color="gray", linestyle="--", label="평균")
plt.title("로트B 측정시각별 온도")                                      # 달고
plt.xlabel("측정시각")
plt.ylabel("온도(℃)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(OUT, "p2_로트B_온도.png"))                    # 찍고
plt.close()

print("로트B 평균 온도:", round(b_mean, 2), "/ 평균보다 높은 줄:", len(lot_b[lot_b["온도"] > b_mean]), "개")
print("저장: outputs/p2_로트B_온도.png /", os.path.exists(os.path.join(OUT, "p2_로트B_온도.png")))
# 해설
#   axhline 에도 label 을 붙이면 범례에 '평균' 이 같이 나와요. label 과 legend 는 짝이에요.
#   평균보다 높은 줄은 '조건 필터' 로 골라서 len 으로 셌어요. 그림에서 점선 위에 있는
#   동그라미를 세어 보면 8개로 같아요. 그림에서 본 것을 숫자로 다시 세는 습관이에요.


# ---------------------------------------------------------------------
# 문제 3. 세어서 막대로 - OP값 90 이상인 줄이 어느 배치에 많나
# ---------------------------------------------------------------------
print("[문제 3]")
high_op = df[df["OP값"] >= 90]
high_count = high_op["배치"].value_counts()

plt.bar(high_count.index, high_count.values)
for name, value in high_count.items():
    plt.text(name, value, value, ha="center", va="bottom")
plt.title("배치별 OP값 90 이상인 줄 수")
plt.ylabel("줄 수")
plt.savefig(os.path.join(OUT, "p3_OP90_막대.png"))
plt.close()

print(high_count.to_dict())
print("검산:", sum(high_count.values), "/ OP값 90 이상 전체", len(high_op))
print("저장: outputs/p3_OP90_막대.png /", os.path.exists(os.path.join(OUT, "p3_OP90_막대.png")))
# 해설
#   ① 먼저 조건 필터로 OP값 90 이상인 줄만 남겨요 (10줄).
#   ② 그 10줄의 배치 열을 value_counts 로 세면 '배치 이름 -> 줄 수' 묶음이 나와요.
#   ③ 그 묶음의 index(이름)와 values(개수)를 bar 의 두 자리에 넣어요.
#   개수는 0 이 뜻을 갖는 값이라 세로축을 자르지 않고 0 부터 그려요 (가이드 K5).
#   검산 10 = 10 이 맞아야 빠짐없이 센 거예요.


# ---------------------------------------------------------------------
# 문제 4. 결과 예측하기 - bins 를 바꾸면 개수가 어떻게 나뉘나
# ---------------------------------------------------------------------
print("[문제 4]")
vals = [10, 11, 12, 12, 13, 19, 20]
c2, e2, _ = plt.hist(vals, bins=2)
plt.close()
경계 = []
for e in e2:
    경계.append(float(e))
개수 = []
for c in c2:
    개수.append(int(c))
print("bins=2 경계:", 경계, "/ 개수:", 개수)
# ↑ 위 코드를 한 줄로 줄이면 (실습 파일에서는 이렇게 써요):
# print("bins=2 경계:", [float(e) for e in e2], "/ 개수:", [int(c) for c in c2])
# [한 줄로 바꾸는 순서]
#   ① .append( ) 괄호 안에 있던 것을 맨 앞에   → float(e)
#   ② for 줄을 콜론(:) 빼고 그 뒤에           → for e in e2
#   ③ 전체를 대괄호 [ ] 로 감싸요             → [float(e) for e in e2]
#   빈 리스트를 만드는 줄(경계 = [])과 .append( ) 는 [ ] 가 대신 해 줘요.
#   마지막으로 print("bins=2 경계:", 경계, "/ 개수:", 개수) 에서 경계 자리에 그 [ ... ] 를 그대로 넣으면 원래 한 줄이 돼요.
#   아래쪽 나머지 반복문도 같은 순서로 바꿔요.
# (int()/float()로 감싸는 이유: NumPy 숫자를 보통 숫자로 바꿔서 깔끔하게 찍으려고)

c5, e5, _ = plt.hist(vals, bins=5)
경계 = []
for e in e5:
    경계.append(float(e))
개수 = []
for c in c5:
    개수.append(int(c))
print("bins=5 경계:", 경계, "/ 개수:", 개수)
# ↑ 위 코드를 한 줄로 줄이면 (실습 파일에서는 이렇게 써요):
# print("bins=5 경계:", [float(e) for e in e5], "/ 개수:", [int(c) for c in c5])
# [한 줄로 바꾸는 순서]
#   ① .append( ) 괄호 안에 있던 것을 맨 앞에   → float(e)
#   ② for 줄을 콜론(:) 빼고 그 뒤에           → for e in e5
#   ③ 전체를 대괄호 [ ] 로 감싸요             → [float(e) for e in e5]
#   빈 리스트를 만드는 줄(경계 = [])과 .append( ) 는 [ ] 가 대신 해 줘요.
#   마지막으로 print("bins=5 경계:", 경계, "/ 개수:", 개수) 에서 경계 자리에 그 [ ... ] 를 그대로 넣으면 원래 한 줄이 돼요.
#   아래쪽 나머지 반복문도 같은 순서로 바꿔요.
# (int()/float()로 감싸는 이유: NumPy 숫자를 보통 숫자로 바꿔서 깔끔하게 찍으려고)
plt.title("값 7개, bins=5")
plt.xlabel("값")
plt.ylabel("개수")
plt.savefig(os.path.join(OUT, "p4_bins5.png"))
plt.close()
print("저장: outputs/p4_bins5.png /", os.path.exists(os.path.join(OUT, "p4_bins5.png")))
# 해설
#   bins 는 칸의 '개수' 예요. 가장 작은 값 10 부터 가장 큰 값 20 까지를 똑같은 폭으로 나눠요.
#   bins=2  -> 폭 5   10~15 칸: 10, 11, 12, 12, 13 (5개) / 15~20 칸: 19, 20 (2개)
#   bins=5  -> 폭 2   10~12: 10, 11 (2개)   12~14: 12, 12, 13 (3개)
#                    14~16: 0개   16~18: 0개   18~20: 19, 20 (2개)
#   경계에 딱 걸린 값(12)은 오른쪽 칸으로 가요. 단, 맨 마지막 칸은 끝값(20)까지 넣어요.
#   칸을 잘게 나누면 가운데에 빈 칸(0개)이 생겨서, 두 덩어리로 갈라진 모양이 보여요.


# ---------------------------------------------------------------------
# 문제 5. 히스토그램 - 세정기 온도는 어디에 몰렸나
# ---------------------------------------------------------------------
print("[문제 5]")
clean = proc["세정기"].dropna()
counts, edges, _ = plt.hist(clean, bins=11)
plt.title("세정기 온도 분포 (bins=11)")
plt.xlabel("세정기 온도(℃)")
plt.ylabel("개수")
plt.savefig(os.path.join(OUT, "p5_세정기_분포.png"))
plt.close()

top = list(counts).index(max(counts))
print("세정기 값 개수:", len(clean), "(전체", len(proc), "줄에서 빈 칸", len(proc) - len(clean), "개를 뺌)")
개수 = []
for c in counts:
    개수.append(int(c))
print("칸마다 개수:", 개수)
# ↑ 위 코드를 한 줄로 줄이면 (실습 파일에서는 이렇게 써요):
# print("칸마다 개수:", [int(c) for c in counts])
# [한 줄로 바꾸는 순서]
#   ① .append( ) 괄호 안에 있던 것을 맨 앞에   → int(c)
#   ② for 줄을 콜론(:) 빼고 그 뒤에           → for c in counts
#   ③ 전체를 대괄호 [ ] 로 감싸요             → [int(c) for c in counts]
#   빈 리스트를 만드는 줄(개수 = [])과 .append( ) 는 [ ] 가 대신 해 줘요.
#   마지막으로 print("칸마다 개수:", 개수) 에서 개수 자리에 그 [ ... ] 를 그대로 넣으면 원래 한 줄이 돼요.
print("합계:", int(sum(counts)))
print("가장 많은 칸:", round(float(edges[top]), 2), "~", round(float(edges[top + 1]), 2), "/", int(counts[top]), "개")
print("저장: outputs/p5_세정기_분포.png /", os.path.exists(os.path.join(OUT, "p5_세정기_분포.png")))
# 해설
#   dropna() 는 빈 칸(NaN)을 뺀 값만 남겨요. 120 - 5 = 115개예요.
#   hist 는 빈 칸을 세지 않으니, 합계(115)가 전체 줄 수(120)와 다르면 빈 칸부터 의심해요.
#   list(counts).index(max(counts)) 는 '가장 큰 개수가 몇 번째 칸인가' 예요.
#   그 칸의 왼쪽 경계는 edges[top], 오른쪽 경계는 edges[top + 1] 이에요 (경계가 칸보다 1개 많아요).
#   그림은 오른쪽(66~67도)에 높은 막대가 몰려 있고, 왼쪽으로 낮은 막대가 길게 늘어져요.
#   가운데가 솟은 종 모양이 아니에요. 값이 한쪽에 몰린 분포예요.


# ---------------------------------------------------------------------
# 문제 6. 색을 입힌 산점도 - 이상 판정은 언제, 몇 도에서 났나
# ---------------------------------------------------------------------
print("[문제 6]")
color_map = proc["result"].map({"정상": "blue", "이상": "red"})
print("색 개수:", color_map.value_counts().to_dict())

plt.figure(figsize=(10, 4))
plt.scatter(proc["측정시각"], proc["소입로온도1존"], color=color_map, alpha=0.6)
plt.axhline(y=856, color="gray", linestyle="--")
plt.axhline(y=865, color="gray", linestyle="--")
plt.title("회차별 소입로온도1존 - 빨강이 이상 판정")
plt.xlabel("측정시각(회차)")
plt.ylabel("소입로온도1존(℃)")
plt.tight_layout()
plt.savefig(os.path.join(OUT, "p6_이상_산점도.png"))
plt.close()

bad = proc[proc["result"] == "이상"]
print("빨간 점 - 856 아래:", len(bad[bad["소입로온도1존"] < 856]),
      "/ 865 위:", len(bad[bad["소입로온도1존"] > 865]),
      "/ 그 사이:", len(bad[(bad["소입로온도1존"] >= 856) & (bad["소입로온도1존"] <= 865)]))
print("빨간 점 - 주간(1~60):", len(bad[bad["측정시각"] <= 60]), "/ 야간(61~120):", len(bad[bad["측정시각"] > 60]))
print("저장: outputs/p6_이상_산점도.png /", os.path.exists(os.path.join(OUT, "p6_이상_산점도.png")))
# 해설
#   map 은 result 열의 값을 하나씩 딕셔너리에서 찾아 색 이름으로 바꿔요 ('이상' -> 'red').
#   색 개수 {'blue': 109, 'red': 11} 이 판정 개수(정상 109, 이상 11)와 같아야 해요.
#   공정 로그의 측정시각은 글자가 아니라 1~120 회차 숫자라서 가로축에 바로 쓸 수 있어요.
#   그림에서 빨간 점은 전부 두 점선 밖(아래 9개, 위 2개)에 있고, 가운데 띠 안에는 하나도 없어요.
#   오른쪽 절반(야간, 61~120)에 빨간 점이 더 많아요. 숫자로 세면 주간 3 / 야간 8 이에요.
#   (& 는 '그리고' 예요. 두 조건을 둘 다 만족하는 줄만 남겨요. 조건마다 괄호를 꼭 씌워요.)


# ---------------------------------------------------------------------
# 문제 7. subplot - 주간과 야간의 온도 분포를 나란히
# ---------------------------------------------------------------------
print("[문제 7]")
edges7 = list(range(850, 874, 2))   # 850, 852, ..., 872 - 두 칸이 똑같은 구간을 쓰게
day = proc[proc["라인"] == "주간"]["소입로온도1존"]
night = proc[proc["라인"] == "야간"]["소입로온도1존"]

plt.figure(figsize=(10, 4))
plt.subplot(1, 2, 1)
day_counts, _, _ = plt.hist(day, bins=edges7)
plt.ylim(0, 30)
plt.title("주간")
plt.xlabel("소입로온도1존(℃)")
plt.ylabel("개수")
plt.subplot(1, 2, 2)
night_counts, _, _ = plt.hist(night, bins=edges7, color="orange")
plt.ylim(0, 30)
plt.title("야간")
plt.xlabel("소입로온도1존(℃)")
plt.ylabel("개수")
plt.suptitle("라인별 소입로온도1존 분포")
plt.tight_layout()
plt.savefig(os.path.join(OUT, "p7_주간_야간.png"))
plt.close()

주간개수 = []
for c in day_counts:
    주간개수.append(int(c))
print("주간:", 주간개수, "합계", int(sum(day_counts)))
야간개수 = []
for c in night_counts:
    야간개수.append(int(c))
print("야간:", 야간개수, "합계", int(sum(night_counts)))
# ↑ 위 코드를 한 줄로 줄이면 (실습 파일에서는 이렇게 써요):
# print("주간:", [int(c) for c in day_counts], "합계", int(sum(day_counts)))
# print("야간:", [int(c) for c in night_counts], "합계", int(sum(night_counts)))
# [한 줄로 바꾸는 순서]
#   ① .append( ) 괄호 안에 있던 것을 맨 앞에   → int(c)
#   ② for 줄을 콜론(:) 빼고 그 뒤에           → for c in day_counts
#   ③ 전체를 대괄호 [ ] 로 감싸요             → [int(c) for c in day_counts]
#   빈 리스트를 만드는 줄(주간개수 = [])과 .append( ) 는 [ ] 가 대신 해 줘요.
#   마지막으로 print("주간:", 주간개수, "합계", int(sum(day_counts))) 에서 주간개수 자리에 그 [ ... ] 를 그대로 넣으면 원래 한 줄이 돼요.
#   아래쪽 나머지 반복문도 같은 순서로 바꿔요.
# (int()/float()로 감싸는 이유: NumPy 숫자를 보통 숫자로 바꿔서 깔끔하게 찍으려고)
print("858도 아래 - 주간:", len(day[day < 858]), "/ 야간:", len(night[night < 858]))
print("저장: outputs/p7_주간_야간.png /", os.path.exists(os.path.join(OUT, "p7_주간_야간.png")))
# 해설
#   bins 에 숫자 하나 대신 '경계 목록' 을 주면, 그 경계 그대로 칸을 나눠요.
#   두 칸이 같은 경계와 같은 세로축(ylim 0~30)을 써야 막대 높이를 그대로 비교할 수 있어요.
#   bins=11 처럼 숫자만 주면 주간·야간이 각자 자기 최소~최대로 칸을 나눠서 칸 폭이 달라져요.
#   title 은 각 subplot 바로 다음에 써야 그 칸의 제목이 돼요. suptitle 은 전체 제목이에요.
#   두 라인 모두 60줄이라 개수를 그대로 비교해도 돼요. 858도 아래 줄이 주간 9 / 야간 20 으로,
#   야간이 낮은 온도 쪽으로 더 넓게 퍼져 있어요. 그림에서 오른쪽(야간) 칸의 왼쪽 막대들이 더 높아요.
