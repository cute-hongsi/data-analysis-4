# =====================================================================
#  10단원 따라 치기 - 가이드 K1~K8의 작은 예시를 직접 쳐 보는 손 풀기
# =====================================================================
#
#  확인 문제(10_시각화_리포트_문제.py)보다 쉬운 연습이에요.
#  가이드에서 본 예시를 내 손으로 치고, 조금씩 끊어서 실행해 봐요.
#
#  사용법
#    1) 가이드(10_시각화_리포트_가이드.md 미리보기)와 이 파일을 나란히 띄워요.
#    2) 단계마다 "쳐 볼 코드"를 보고, 그 아래 빈자리에 직접 타이핑해요. 복사하지 말고요.
#    3) 친 줄을 마우스로 골라서 Shift + Enter 를 눌러요. 아래 터미널에서 실행돼요.
#    4) 터미널에 나온 결과를 "기대 결과"와 비교해요. 똑같으면 맞게 친 거예요.
#
#  그림 단계는 이렇게 비교해요
#    - 그림은 창을 띄우지 않고 png 파일로 저장해요. 터미널에는 "저장 끝"만 찍혀요.
#    - png 는 터미널이 열려 있는 폴더(보통 data-analysis-4)에 생겨요.
#      VS Code 왼쪽 탐색기에서 눌러 열고, "기대 결과"에 적힌 가이드 그림
#      (데이터분석_가이드/images/10_....png)과 나란히 놓고 비교해요.
#    - 다 본 png 는 지워도 돼요.
#    - 그림 단계를 Shift + Enter 로 실행하면 터미널에 이런 줄이 섞여 나와요.
#        Text(0.5, 1.0, '이상 건수')
#        <BarContainer object of 3 artists>
#        [<matplotlib.lines.Line2D object at 0x...>]
#      터미널은 print 가 없어도 명령마다 돌려받은 것을 찍어 줘서 그래요. 오류가 아니에요.
#      "기대 결과"에는 print 로 찍은 줄만 적었어요. 0x 뒤의 숫자는 실행할 때마다 달라요.
#    - 이 터미널에서는 plt.show() 를 안 부르면 그림 창이 뜨지 않아요. 파일로만 저장돼요.
#
#  알아 둘 것
#    - 터미널은 앞에서 실행한 변수를 기억해요. 그래서 처음에는 아래 "준비 줄"부터
#      골라서 실행하고, 같은 K 안에서는 위 단계부터 순서대로 실행해요.
#    - K마다 첫 단계에서 필요한 값을 새로 만들어요. 그래서 K 하나만 골라서 해도 돼요.
#      (준비 줄은 언제나 먼저 실행해요.)
#    - for, if, def 처럼 들여 쓴 묶음은 첫 줄부터 묶음의 마지막 줄까지 한꺼번에 골라서 실행해요.
#      묶음이 끝나면 빈 줄을 하나 두고 다음 줄(print 등)을 써요. 터미널은 빈 줄을 보고 묶음이 끝난 걸 알아요.
#      그래도 SyntaxError 가 나면, 묶음과 그다음 줄을 따로 골라 실행해요.
#    - 준비 줄에서 한글 글꼴(Malgun Gothic)과 빼기 기호 설정을 해 둬요 (가이드 "시작하기 전에").
#      그래서 아래 단계에는 import 와 글꼴 두 줄을 다시 안 써요.
#    - ModuleNotFoundError: No module named 'pandas' (또는 'matplotlib') 가 나오면
#      Ctrl + Shift + P → Python: Select Interpreter → 경로에 pythoncore-3.15-64 가 있는 것을 골라요.
#      그 파이썬에 numpy · pandas · matplotlib 이 있어요. C:\Python315 는 없어요.
#    - 파일 전체를 ▶ 버튼으로 실행해도 돼요. 처음 상태에서는 아무것도 안 찍혀요.
# =====================================================================

# ----- 준비 줄: 맨 처음에 이 부분을 골라서 Shift + Enter 하세요 -----
# 이 부분은 준비 코드라 몰라도 돼요. (도구 불러오기, 한글 글꼴, data 폴더 위치)
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False

try:
    DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
except NameError:  # shortcut: Shift+Enter(터미널)로 실행하면 __file__ 이 없어서 이 컴퓨터 경로를 직접 씀, 저장소를 옮기면 고치기
    DATA = "C:/Users/lenovo/Documents/GitHub/data-analysis-4/data"


# ===== 시작하기 전에. 진짜 파일 열어 보기 (가이드 "오늘 쓰는 데이터") =====

# [0-1] 하려는 일: 18_열처리.csv 를 읽고 크기와 앞 3줄을 봐요.
# 쳐 볼 코드:
#   heat = pd.read_csv(os.path.join(DATA, "18_열처리.csv"), encoding="utf-8-sig")
#   print(heat.shape)
#   print(heat.head(3))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   (297, 7)
#      라인  소입로온도  제어출력  건조출력   세정기    CP값  판정
#   0  주간  861.9  42.9  24.7  60.7  0.451  정상
#   1  주간  857.8  68.5  20.1  61.6  0.449  정상
#   2  주간  860.4  70.8  26.0  62.5  0.448  정상
# 💡 한글 폭 때문에 칸이 삐뚤게 보여도 괜찮아요.


# ===== K1. 표에서 열 꺼내고, 줄 고르고, 그룹으로 묶기 (가이드 K1) =====

# [K1-1] 하려는 일: 리스트 안의 리스트에서 온도만 모아 평균을 내요. 01 방식이에요.
# 쳐 볼 코드:
#   rows = [
#       ["주간", 860.1, "정상"],
#       ["주간", 852.3, "이상"],
#       ["야간", 859.8, "정상"],
#       ["야간", 861.0, "정상"],
#       ["특근", 868.7, "이상"],
#   ]
#   temps = []
#   for row in rows:
#       temps.append(row[1])
#
#   print(temps)
#   print(round(sum(temps) / len(temps), 2))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [860.1, 852.3, 859.8, 861.0, 868.7]
#   860.38

# [K1-2] 하려는 일: 같은 다섯 줄을 pandas 표로 만들고, 온도 열을 이름으로 꺼내요.
# 쳐 볼 코드:
#   df = pd.DataFrame({
#       "라인": ["주간", "주간", "야간", "야간", "특근"],
#       "온도": [860.1, 852.3, 859.8, 861.0, 868.7],
#       "판정": ["정상", "이상", "정상", "정상", "이상"],
#   })
#   print(df["온도"].tolist())
#   print(round(df["온도"].mean(), 2))
#   print((df["온도"] < 855).sum())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [860.1, 852.3, 859.8, 861.0, 868.7]
#   860.38
#   1
# 💡 True 를 1, False 를 0 으로 쳐서 더하면 855 보다 작은 값의 개수예요.

# [K1-3] 하려는 일: 판정이 '이상'인 줄만 남기고, 주간 줄의 온도만 꺼내요.
# 쳐 볼 코드:
#   print(df[df["판정"] == "이상"])
#   print(df[df["라인"] == "주간"]["온도"].tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#      라인     온도  판정
#   1  주간  852.3  이상
#   4  특근  868.7  이상
#   [860.1, 852.3]
# 💡 왼쪽부터 읽어요: 주간 줄만 고르고 → 그 표에서 온도 열.

# [K1-4] 하려는 일: 라인마다 평균 온도를 groupby 로 구하고, 주간·야간·특근 순서로 다시 세워요.
# 쳐 볼 코드:
#   mean_by_line = df.groupby("라인")["온도"].mean()
#   print(mean_by_line.round(2).to_dict())
#   lines = ["주간", "야간", "특근"]
#   print(mean_by_line.reindex(lines).round(2).to_dict())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   {'야간': 860.4, '주간': 856.2, '특근': 868.7}
#   {'주간': 856.2, '야간': 860.4, '특근': 868.7}
# 💡 groupby 는 가나다순이에요. reindex(lines) 로 내가 정한 순서가 돼요.

# [K1-5] 하려는 일: 조건 두 개를 & 로 이어요. 먼저 소괄호 없이 쳐 봐요.
# 쳐 볼 코드:
#   print(df[df["온도"] > 855 & df["온도"] < 865])
# ↓ 여기에 직접 쳐 보세요


# 기대 결과 (오류가 나는 게 정상이에요. 오류 메시지의 마지막 줄):
#   TypeError: Cannot perform 'rand_' with a dtyped [float64] array and scalar of type [bool]

# [K1-6] 하려는 일: 조건마다 소괄호를 씌워 다시 해요.
# 쳐 볼 코드:
#   print(df[(df["온도"] > 855) & (df["온도"] < 865)])
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#      라인     온도  판정
#   0  주간  860.1  정상
#   2  야간  859.8  정상
#   3  야간  861.0  정상
# 💡 & 는 > 보다 먼저 계산돼요. 그래서 소괄호로 "비교 먼저"를 정해 줘요.


# ===== K2. 칸 여러 개 - plt.subplot 에서 plt.subplots 로 (가이드 K2) =====

# [K2-1] 하려는 일: 막대그림 두 개를 09 방식(plt.subplot)으로 한 장에 나란히 그려요.
# 쳐 볼 코드:
#   plt.figure(figsize=(8, 3))
#   plt.subplot(1, 2, 1)
#   plt.bar(["주간", "야간", "특근"], [7, 3, 2])
#   plt.title("이상 건수")
#   plt.subplot(1, 2, 2)
#   plt.bar(["주간", "야간", "특근"], [7.0, 3.0, 2.0], color="tab:orange")
#   plt.title("이상 비율(%)")
#   plt.suptitle("칸 두 개짜리 그림")
#   plt.tight_layout()
#   plt.savefig("k2_09방식.png")
#   plt.close()
#   print("저장 끝")
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   저장 끝
#   그림: k2_09방식.png 를 가이드 그림 images/10_k2_two.png 와 비교해요.

# [K2-2] 하려는 일: 같은 그림을 이번 단원 방식(fig, axes = plt.subplots)으로 그려요.
# 쳐 볼 코드:
#   fig, axes = plt.subplots(1, 2, figsize=(8, 3))
#   print(axes.shape)
#   axes[0].bar(["주간", "야간", "특근"], [7, 3, 2])
#   axes[0].set_title("이상 건수")
#   axes[1].bar(["주간", "야간", "특근"], [7.0, 3.0, 2.0], color="tab:orange")
#   axes[1].set_title("이상 비율(%)")
#   fig.suptitle("칸 두 개짜리 그림")
#   fig.tight_layout()
#   fig.savefig("k2_10방식.png")
#   plt.close(fig)
#   print("저장 끝")
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   (2,)
#   저장 끝
#   그림: k2_10방식.png 도 images/10_k2_two.png 와 같아요. K2-1 그림과 똑같아요.
# 💡 칸 번호는 0부터예요. 칸에서 제목을 정할 때는 set_title 이에요.

# [K2-3] 하려는 일: 칸에 09처럼 title 을 써 보고, 칸의 title 이 무엇인지 찍어 봐요.
# 쳐 볼 코드:
#   fig, axes = plt.subplots(1, 2)
#   axes[0].title("제목")
# ↓ 여기에 직접 쳐 보세요


# 기대 결과 (오류가 나는 게 정상이에요. 오류 메시지의 마지막 줄):
#   TypeError: 'Text' object is not callable

# [K2-4] 하려는 일: 칸의 title 이 무엇인지 보고, set_title 로 바르게 정해요.
# 쳐 볼 코드:
#   print(type(axes[0].title))
#   axes[0].set_title("제목")
#   print(axes[0].get_title())
#   plt.close(fig)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   <class 'matplotlib.text.Text'>
#   제목
# 💡 그리는 명령은 그대로, 값을 정하는 명령(제목·축 이름·범위·눈금)은 set_ 가 붙어요.

# [K2-5] 하려는 일: 2줄 2칸을 만들고, axes[0] 에 바로 그려 봐요.
# 쳐 볼 코드:
#   fig, axes = plt.subplots(2, 2)
#   print(axes.shape)
#   axes[0].hist([1, 2, 2, 3])
# ↓ 여기에 직접 쳐 보세요


# 기대 결과 (마지막 줄은 오류가 나는 게 정상이에요):
#   (2, 2)
#   AttributeError: 'numpy.ndarray' object has no attribute 'hist'

# [K2-6] 하려는 일: 번호를 두 개 줘서 왼쪽 위 칸 하나에 그려요.
# 쳐 볼 코드:
#   axes[0][0].hist([1, 2, 2, 3])
#   plt.close(fig)
#   print("그렸어요")
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   그렸어요
# 💡 09의 subplot(2, 2, 1·2·3·4) = axes[0][0] · [0][1] · [1][0] · [1][1]

# [K2-7] 하려는 일: 네 칸에 제목과 x축 이름을 달고, tight_layout 없이 저장해요.
# 쳐 볼 코드:
#   fig, axes = plt.subplots(2, 2, figsize=(7, 5))
#   axes[0][0].plot([1, 2, 3], [3, 1, 2])
#   axes[0][0].set_title("왼쪽 위 [0][0]")
#   axes[0][0].set_xlabel("가로축 이름")
#   axes[0][1].bar(["가", "나"], [3, 5])
#   axes[0][1].set_title("오른쪽 위 [0][1]")
#   axes[0][1].set_xlabel("가로축 이름")
#   axes[1][0].hist([1, 2, 2, 3, 3, 3])
#   axes[1][0].set_title("왼쪽 아래 [1][0]")
#   axes[1][1].scatter([1, 2, 3], [2, 4, 5])
#   axes[1][1].set_title("오른쪽 아래 [1][1]")
#   fig.suptitle("subplots(2, 2) - 칸 이름표")
#   fig.savefig("k2_겹침.png")
#   print("저장 끝")
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   저장 끝
#   그림: k2_겹침.png 를 images/10_tight_before.png 와 비교해요. 글자가 두 군데 겹쳐요.

# [K2-8] 하려는 일: 같은 fig 에 tight_layout 한 줄만 더해서 다시 저장해요.
# 쳐 볼 코드:
#   fig.tight_layout()
#   fig.savefig("k2_정리.png")
#   plt.close(fig)
#   print("저장 끝")
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   저장 끝
#   그림: k2_정리.png 를 images/10_tight_after.png 와 비교해요. 겹친 곳이 없어요.

# [K2-9] 하려는 일: 두 목록의 같은 자리끼리 짝지어 꺼내요. 먼저 01 방식, 그다음 zip.
# 쳐 볼 코드:
#   names = ["칸0", "칸1", "칸2"]
#   bins_list = [8, 10, 24]
#   for i in range(3):
#       print(names[i], bins_list[i])
#
#   for name, b in zip(names, bins_list):
#       print(name, b)
#
# ↓ 여기에 직접 쳐 보세요


# 기대 결과 (같은 세 줄이 두 번):
#   칸0 8
#   칸1 10
#   칸2 24
#   칸0 8
#   칸1 10
#   칸2 24

# [K2-10] 하려는 일: 두 칸을 sharey 없이 그려서 세로축 위 끝을 비교해요.
# 쳐 볼 코드:
#   fig, axes = plt.subplots(1, 2, figsize=(7, 3))
#   axes[0].bar(["가", "나"], [3, 5])
#   axes[0].set_title("A 설비")
#   axes[1].bar(["가", "나"], [30, 50])
#   axes[1].set_title("B 설비")
#   print(axes[0].get_ylim()[1])
#   print(axes[1].get_ylim()[1])
#   fig.tight_layout()
#   fig.savefig("k2_자따로.png")
#   plt.close(fig)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   5.25
#   52.5
#   그림: k2_자따로.png 를 images/10_sharey_off.png 와 비교해요. 두 칸 막대가 똑같아 보여요.

# [K2-11] 하려는 일: 같은 그림에 sharey=True 를 줘서 자를 맞춰요.
# 쳐 볼 코드:
#   fig, axes = plt.subplots(1, 2, figsize=(7, 3), sharey=True)
#   axes[0].bar(["가", "나"], [3, 5])
#   axes[0].set_title("A 설비")
#   axes[1].bar(["가", "나"], [30, 50])
#   axes[1].set_title("B 설비")
#   print(axes[0].get_ylim()[1])
#   print(axes[1].get_ylim()[1])
#   fig.tight_layout()
#   fig.savefig("k2_자같이.png")
#   plt.close(fig)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   52.5
#   52.5
#   그림: k2_자같이.png 를 images/10_sharey_on.png 와 비교해요. A 설비 막대가 바닥에 낮게 깔려요.


# ===== K3. 히스토그램 - bins 와 밀도 (가이드 K3) =====

# [K3-1] 하려는 일: 값 11개를 칸 2개로 나눠 몇 개씩 들어가는지 for 로 세요. 01 방식이에요.
# 쳐 볼 코드:
#   values = [1, 2, 2, 3, 3, 3, 4, 4, 5, 9, 10]
#   bins = 2
#   low = min(values)
#   high = max(values)
#   width = (high - low) / bins
#   counts = [0] * bins
#   for v in values:
#       k = int((v - low) / width)
#       if k == bins:
#           k = bins - 1
#       counts[k] = counts[k] + 1
#
#   print(width)
#   print(counts)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   4.5
#   [9, 2]
# 💡 맨 끝 값 10 은 칸 번호가 2 로 나와서(칸 밖) 마지막 칸(1번)으로 돌려 넣어요.

# [K3-2] 하려는 일: 같은 일을 np.histogram 으로 하고, 칸 9개로도 세어 봐요.
# 쳐 볼 코드:
#   counts, edges = np.histogram(values, bins=2)
#   print(counts)
#   print(edges)
#   counts9, edges9 = np.histogram(values, bins=9)
#   print(counts9)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [9 2]
#   [ 1.   5.5 10. ]
#   [1 2 3 2 1 0 0 0 2]
# 💡 경계(edges)는 칸 수 + 1 개예요.

# [K3-3] 하려는 일: bins=2 와 bins=9 를 두 칸에 나란히 그려요.
# 쳐 볼 코드:
#   fig, axes = plt.subplots(1, 2, figsize=(8, 3), sharey=True)
#   axes[0].hist(values, bins=2, edgecolor="white")
#   axes[0].set_title("bins=2")
#   axes[1].hist(values, bins=9, edgecolor="white")
#   axes[1].set_title("bins=9")
#   fig.suptitle("같은 값 11개, 칸 수만 다름")
#   fig.tight_layout()
#   fig.savefig("k3_bins.png")
#   plt.close(fig)
#   print("저장 끝")
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   저장 끝
#   그림: k3_bins.png 를 images/10_bins.png 와 비교해요. 오른쪽(bins=9)에만 9~10 의 딴 무리가 보여요.

# [K3-4] 하려는 일: 봉우리(양옆보다 높은 막대) 개수를 세는 함수를 만들어요. 풀어 쓴 if/else 예요.
# 쳐 볼 코드:
#   def peaks(values):
#       found = 0
#       for i in range(len(values)):
#           if i > 0:
#               left = values[i - 1]
#           else:
#               left = -1
#           if i < len(values) - 1:
#               right = values[i + 1]
#           else:
#               right = -1
#           if values[i] > left and values[i] > right and values[i] > 0:
#               found += 1
#       return found
#
#   print(peaks([9, 2]))
#   print(peaks([1, 2, 3, 2, 1, 0, 0, 0, 2]))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   1
#   2
# 💡 한 줄 버전(실습 파일): left = values[i - 1] if i > 0 else -1

# [K3-5] 하려는 일: 막대 높이를 밀도로 바꾸고, 넓이 합이 1 인지 확인해요.
# 쳐 볼 코드:
#   dens, edges = np.histogram(values, bins=2, density=True)
#   dens_list = []
#   for d in dens:
#       dens_list.append(round(float(d), 4))
#
#   print("밀도:", dens_list)
#   width = edges[1] - edges[0]
#   print(round(9 / (11 * width), 4))
#   print((dens * width).sum())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   밀도: [0.1818, 0.0404]
#   0.1818
#   1.0
# 💡 밀도 = 개수 ÷ (전체 개수 × 칸 폭). 한 줄 버전: [round(float(d), 4) for d in dens]


# ===== K4. KDE - 점마다 작은 산을 세워 더한 곡선 (가이드 K4) =====

# [K4-1] 하려는 일: 점 2, 3, 7 에 대해 자리 2, 5, 7 의 높이를 구해서 더해요.
# 쳐 볼 코드:
#   points = np.array([2, 3, 7])
#   band = 1.0
#   for spot in [2, 5, 7]:
#       bell = np.exp(-0.5 * ((spot - points) / band) ** 2)
#       print(spot, bell.round(3), bell.sum().round(3))
#
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   2 [1.    0.607 0.   ] 1.607
#   5 [0.011 0.135 0.135] 0.282
#   7 [0. 0. 1.] 1.0
# 💡 점까지 거리 0 이면 높이 1, 멀수록 0 에 가까워요.

# [K4-2] 하려는 일: kde_curve 함수를 만들고, 밴드폭 셋으로 곡선을 그려요.
# 쳐 볼 코드:
#   def kde_curve(values, band):
#       grid = np.linspace(values.min() - 2, values.max() + 2, 200)
#       dens = []
#       for g in grid:
#           bell = np.exp(-0.5 * ((g - values) / band) ** 2)
#           dens.append(bell.sum() / (len(values) * band * np.sqrt(2 * np.pi)))
#       return grid, np.array(dens)
#
#   plt.figure(figsize=(7, 3.5))
#   for band in (0.4, 1.0, 2.5):
#       grid, dens = kde_curve(points, band)
#       plt.plot(grid, dens, label="밴드폭 " + str(band))
#
#   plt.scatter(points, [0, 0, 0], color="black", zorder=3, label="점 세 개")
#   plt.title("점 3개로 만든 KDE 곡선")
#   plt.xlabel("값")
#   plt.ylabel("밀도")
#   plt.legend()
#   plt.tight_layout()
#   plt.savefig("k4_kde.png")
#   plt.close()
#   print("저장 끝")
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   저장 끝
#   그림: k4_kde.png 를 images/10_kde.png 와 비교해요. 파랑 봉우리 3개, 주황 2개, 초록 1개.

# [K4-3] 하려는 일: KDE 곡선을 개수 막대와 밀도 막대 위에 각각 얹어 봐요.
# 쳐 볼 코드:
#   values = np.array([1, 2, 2, 3, 3, 3, 4, 4, 5, 9, 10])
#   grid, dens = kde_curve(values, 1.0)
#   fig, axes = plt.subplots(1, 2, figsize=(9, 3.5))
#   axes[0].hist(values, bins=9, edgecolor="white")
#   axes[0].plot(grid, dens, color="crimson")
#   axes[0].set_title("개수 막대 + KDE 곡선")
#   axes[1].hist(values, bins=9, density=True, edgecolor="white")
#   axes[1].plot(grid, dens, color="crimson")
#   axes[1].set_title("밀도 막대 + KDE 곡선")
#   fig.tight_layout()
#   fig.savefig("k4_kde_hist.png")
#   plt.close(fig)
#   print(round(float(dens.max()), 3))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   0.207
#   그림: k4_kde_hist.png 를 images/10_kde_hist.png 와 비교해요. 왼쪽은 곡선이 바닥에 깔려요.


# ===== K5. 박스플롯 - 다섯 숫자로 줄인 그림 (가이드 K5) =====

# [K5-1] 하려는 일: 값 9개의 Q1·중앙값·Q3, 한계, 수염 끝, 튄 값을 손으로(pandas) 구해요.
# 쳐 볼 코드:
#   s = pd.Series([4, 5, 6, 6, 7, 8, 8, 9, 20])
#   q1 = s.quantile(0.25)
#   q2 = s.quantile(0.50)
#   q3 = s.quantile(0.75)
#   iqr = q3 - q1
#   lo = q1 - 1.5 * iqr
#   hi = q3 + 1.5 * iqr
#   print(q1, q2, q3)
#   print(iqr, lo, hi)
#   inside = s[(s >= lo) & (s <= hi)]
#   print(inside.min(), inside.max())
#   print(s[(s < lo) | (s > hi)].tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   6.0 7.0 8.0
#   2.0 3.0 11.0
#   4 9
#   [20]
# 💡 위 한계는 11 이지만 수염은 9 에서 멈춰요. 9 와 11 사이에 실제 값이 없어서예요.

# [K5-2] 하려는 일: 박스플롯을 그리고, 그림이 쓴 중앙값·수염 끝을 그림에서 다시 꺼내요.
# 쳐 볼 코드:
#   values = [4, 5, 6, 6, 7, 8, 8, 9, 20]
#   plt.figure(figsize=(4, 5))
#   box = plt.boxplot([values], patch_artist=True)
#   plt.xticks([1], ["값 9개"])
#   plt.title("박스플롯 하나")
#   plt.grid(True, alpha=0.3)
#   plt.tight_layout()
#   plt.savefig("k5_box.png")
#   plt.close()
#   medians = []
#   for m in box["medians"]:
#       medians.append(float(m.get_ydata()[0]))
#
#   whiskers = []
#   for w in box["whiskers"]:
#       whiskers.append(float(w.get_ydata()[1]))
#
#   print("중앙값 선:", medians)
#   print("수염 끝:", whiskers)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   중앙값 선: [7.0]
#   수염 끝: [4.0, 9.0]
#   그림: k5_box.png 를 images/10_boxplot.png 와 비교해요. 20 에 동그라미 점 하나.
# 💡 K5-1 의 손 계산과 같은 숫자예요.

# [K5-3] 하려는 일: 두 반을 박스 두 개로 나란히 그려요.
# 쳐 볼 코드:
#   a = [48, 49, 50, 51, 52]
#   b = [30, 40, 50, 60, 70]
#   plt.figure(figsize=(4.5, 4))
#   plt.boxplot([a, b], patch_artist=True)
#   plt.xticks([1, 2], ["A반", "B반"])
#   plt.title("두 반을 나란히")
#   plt.tight_layout()
#   plt.savefig("k5_two.png")
#   plt.close()
#   print("저장 끝")
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   저장 끝
#   그림: k5_two.png 를 images/10_box_two.png 와 비교해요. 가운데 선은 둘 다 50, 네모 크기가 달라요.

# [K5-4] 하려는 일: 표에서 라인마다 세정기 값을 골라 목록으로 만들어요. 풀어 쓴 for 예요.
# 쳐 볼 코드:
#   wash_df = pd.DataFrame({
#       "라인": ["주간", "주간", "주간", "야간", "야간", "야간"],
#       "세정기": [66.0, 67.0, 68.0, 66.5, 66.6, 66.7],
#   })
#   two_lines = ["주간", "야간"]
#   groups = []
#   for name in two_lines:
#       groups.append(wash_df[wash_df["라인"] == name]["세정기"].values)
#
#   print(groups)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [array([66., 67., 68.]), array([66.5, 66.6, 66.7])]
# 💡 한 줄 버전(실습 파일): [wash_df[wash_df["라인"] == name]["세정기"].values for name in two_lines]
#    (가이드는 표 이름을 df, 목록 이름을 lines 로 썼어요. 여기서는 K1 의 df·lines 와 안 섞이게 이름을 바꿨어요.)

# [K5-5] 하려는 일: 인터넷 예제처럼 labels= 로 이름을 붙여 봐요.
# 쳐 볼 코드:
#   plt.boxplot(groups, labels=two_lines)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과 (오류가 나는 게 정상이에요. 오류 메시지의 마지막 줄):
#   TypeError: boxplot() got an unexpected keyword argument 'labels'. Did you mean 'label'?
# 💡 label 로 바꾸지 마세요. 이름만 비슷하고 뜻이 다른 옵션이에요.

# [K5-6] 하려는 일: plt.xticks 로 이름을 붙여 다시 그려요.
# 쳐 볼 코드:
#   plt.close("all")
#   plt.figure(figsize=(4, 3))
#   plt.boxplot(groups, patch_artist=True)
#   plt.xticks([1, 2], two_lines)
#   plt.savefig("k5_lines.png")
#   plt.close()
#   print("저장 끝")
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   저장 끝
#   그림: k5_lines.png 를 images/10_box_lines.png 와 비교해요. 주간 네모는 크고 야간 네모는 납작해요.


# ===== K6. 평균 막대와 오차범위 (가이드 K6) =====

# [K6-1] 하려는 일: A반·B반 표를 만들고 반마다 평균을 구해요. 09 방식의 평균 막대에 쓰는 값이에요.
# 쳐 볼 코드:
#   score = pd.DataFrame({
#       "반": ["A반"] * 5 + ["B반"] * 5,
#       "점수": [48, 49, 50, 51, 52, 30, 40, 50, 60, 70],
#   })
#   order = ["A반", "B반"]
#   mean = score.groupby("반")["점수"].mean().reindex(order)
#   print(mean.to_dict())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   {'A반': 50.0, 'B반': 50.0}
# 💡 ["A반"] * 5 는 "A반" 을 다섯 번 이어 붙인 리스트예요.

# [K6-2] 하려는 일: 반마다 표준편차를 구하고, 수염의 위·아래 끝을 계산해요.
# 쳐 볼 코드:
#   std = score.groupby("반")["점수"].std().reindex(order)
#   print(std.round(2).to_dict())
#   print((mean + std).round(2).to_dict())
#   print((mean - std).round(2).to_dict())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   {'A반': 1.58, 'B반': 15.81}
#   {'A반': 51.58, 'B반': 65.81}
#   {'A반': 48.42, 'B반': 34.19}

# [K6-3] 하려는 일: 평균 막대(왼쪽)와 오차범위를 단 막대(오른쪽)를 나란히 그려요.
# 쳐 볼 코드:
#   fig, axes = plt.subplots(1, 2, figsize=(8, 3.5), sharey=True)
#   axes[0].bar(order, mean.values)
#   axes[0].set_title("평균만")
#   axes[1].bar(order, mean.values, yerr=std.values, capsize=8, ecolor="black")
#   axes[1].set_title("평균 + 오차범위(수염은 표준편차)")
#   axes[0].set_ylim(0, 75)
#   fig.tight_layout()
#   fig.savefig("k6_bar.png")
#   plt.close(fig)
#   print("저장 끝")
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   저장 끝
#   그림: k6_bar.png 를 images/10_mean_bar.png 와 비교해요. 오른쪽에서만 B반 수염이 34~66 으로 길어요.


# ===== K7. 산점도와 상관계수 (가이드 K7) =====

# [K7-1] 하려는 일: 짝 하나씩 상관계수를 구해요. 이전 방식이에요.
# 쳐 볼 코드:
#   t = pd.DataFrame({
#       "x": [1, 2, 3, 4, 5],
#       "같이오름": [2, 4, 5, 8, 10],
#       "반대로": [10, 8, 6, 4, 2],
#       "제멋대로": [5, 1, 6, 2, 5],
#   })
#   print(round(t["x"].corr(t["같이오름"]), 3))
#   print(round(t["x"].corr(t["반대로"]), 3))
#   print(round(t["x"].corr(t["제멋대로"]), 3))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   0.99
#   -1.0
#   0.073

# [K7-2] 하려는 일: 모든 짝을 t.corr() 표 하나로 봐요.
# 쳐 볼 코드:
#   print(t.corr().round(2))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#            x  같이오름   반대로  제멋대로
#   x     1.00  0.99 -1.00  0.07
#   같이오름  0.99  1.00 -0.99 -0.01
#   반대로  -1.00 -0.99  1.00 -0.07
#   제멋대로  0.07 -0.01 -0.07  1.00
# 💡 대각선은 자기 자신과의 짝이라 1, 위아래는 거울이에요.

# [K7-3] 하려는 일: 세 짝을 산점도 세 칸으로 그려요.
# 쳐 볼 코드:
#   x = [1, 2, 3, 4, 5]
#   fig, axes = plt.subplots(1, 3, figsize=(10, 3), sharey=True)
#   axes[0].scatter(x, [2, 4, 5, 8, 10])
#   axes[0].set_title("같이 오름 (0.99)")
#   axes[1].scatter(x, [10, 8, 6, 4, 2], color="crimson")
#   axes[1].set_title("반대로 (-1.0)")
#   axes[2].scatter(x, [5, 1, 6, 2, 5], color="gray")
#   axes[2].set_title("제멋대로 (0.07)")
#   fig.tight_layout()
#   fig.savefig("k7_scatter.png")
#   plt.close(fig)
#   print("저장 끝")
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   저장 끝
#   그림: k7_scatter.png 를 images/10_scatter3.png 와 비교해요.

# [K7-4] 하려는 일: 짝의 순서를 바꿔 재 봐요. (함정 4)
# 쳐 볼 코드:
#   print(round(t["x"].corr(t["반대로"]), 3))
#   print(round(t["반대로"].corr(t["x"]), 3))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   -1.0
#   -1.0
# 💡 순서를 바꿔도 같아요. 상관계수에는 "누가 원인인지"가 없어요.

# [K7-5] 하려는 일: 글자 열이 섞인 표에 corr() 를 그냥 불러 봐요. (함정 3)
# 쳐 볼 코드:
#   t2 = pd.DataFrame({
#       "라인": ["주간", "야간", "주간", "특근"],
#       "온도": [860, 855, 862, 858],
#       "출력": [70, 95, 62, 78],
#   })
#   print(t2.corr())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과 (오류가 나는 게 정상이에요. 오류 메시지의 마지막 줄):
#   ValueError: could not convert string to float: '주간'

# [K7-6] 하려는 일: numeric_only=True 로 숫자 열만 재고, 빠진 열을 찍어요.
# 쳐 볼 코드:
#   cm = t2.corr(numeric_only=True)
#   print(cm.round(3))
#   missing = []
#   for c in t2.columns:
#       if c not in cm.columns:
#           missing.append(c)
#
#   print("빠진 열:", missing)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#          온도     출력
#   온도  1.000 -0.995
#   출력 -0.995  1.000
#   빠진 열: ['라인']
# 💡 라인은 "상관이 없는" 게 아니라 "재지 않은" 거예요.
#    한 줄 버전(실습 파일): [c for c in t2.columns if c not in cm.columns]


# ===== K8. 히트맵 - 숫자 표를 색으로 칠하기 (가이드 K8) =====

# [K8-1] 하려는 일: 상관계수 표를 숫자로 먼저 봐요. 이전 방식이에요.
# 쳐 볼 코드:
#   t = pd.DataFrame({
#       "x": [1, 2, 3, 4, 5],
#       "같이오름": [2, 4, 5, 8, 10],
#       "반대로": [10, 8, 6, 4, 2],
#       "제멋대로": [5, 1, 6, 2, 5],
#   })
#   cm = t.corr()
#   print(cm.shape)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   (4, 4)
# 💡 숫자 16개를 하나씩 읽어야 해요. 표 전체는 K7-2 와 같아요.

# [K8-2] 하려는 일: 2x2 표를 imshow 로 칠하고, 색의 양 끝 숫자를 봐요. vmin·vmax 없이요.
# 쳐 볼 코드:
#   table = [[1.0, 0.1],
#            [0.1, 1.0]]
#   fig, ax = plt.subplots(figsize=(4, 3.2))
#   im = ax.imshow(table, cmap="coolwarm")
#   fig.colorbar(im, ax=ax)
#   ax.set_title("vmin·vmax 없음")
#   fig.tight_layout()
#   fig.savefig("k8_자없음.png")
#   plt.close(fig)
#   print(im.get_clim())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   (0.1, 1.0)
#   그림: k8_자없음.png 를 images/10_vmin_none.png 와 비교해요. 0.1 이 가장 진한 파랑이에요.

# [K8-3] 하려는 일: 같은 표를 vmin=-1, vmax=1 로 칠해요.
# 쳐 볼 코드:
#   fig, ax = plt.subplots(figsize=(4, 3.2))
#   im = ax.imshow(table, cmap="coolwarm", vmin=-1, vmax=1)
#   fig.colorbar(im, ax=ax)
#   ax.set_title("vmin=-1, vmax=1")
#   fig.tight_layout()
#   fig.savefig("k8_자고정.png")
#   plt.close(fig)
#   print(im.get_clim())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   (-1.0, 1.0)
#   그림: k8_자고정.png 를 images/10_vmin_fixed.png 와 비교해요. 0.1 이 거의 흰색이에요.

# [K8-4] 하려는 일: 표의 "줄 i, 칸 j" 값을 그림의 어느 자리(x, y)에 써야 하는지 따라가요.
# 쳐 볼 코드:
#   for i in range(2):
#       for j in range(2):
#           print("줄", i, "칸", j, "값", table[i][j], "-> 글자 자리 x =", j, "y =", i)
#
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   줄 0 칸 0 값 1.0 -> 글자 자리 x = 0 y = 0
#   줄 0 칸 1 값 0.1 -> 글자 자리 x = 1 y = 0
#   줄 1 칸 0 값 0.1 -> 글자 자리 x = 0 y = 1
#   줄 1 칸 1 값 1.0 -> 글자 자리 x = 1 y = 1
# 💡 칸 번호 j 가 x, 줄 번호 i 가 y 예요. 그래서 ax.text(j, i, ...) 로 써요.

# [K8-5] 하려는 일: 4x4 상관계수 표를 히트맵으로 그리고 칸마다 숫자를 얹어요.
# 쳐 볼 코드:
#   fig, ax = plt.subplots(figsize=(5.5, 4.5))
#   im = ax.imshow(cm.values, cmap="coolwarm", vmin=-1, vmax=1)
#   ax.set_xticks(range(len(cm.columns)), list(cm.columns))
#   ax.set_yticks(range(len(cm.index)), list(cm.index))
#   for i in range(len(cm.index)):
#       for j in range(len(cm.columns)):
#           ax.text(j, i, format(cm.iloc[i, j], ".2f"), ha="center", va="center")
#
#   fig.colorbar(im, ax=ax, label="상관계수")
#   ax.set_title("상관계수 히트맵")
#   fig.tight_layout()
#   fig.savefig("k8_heatmap.png")
#   plt.close(fig)
#   print(format(cm.iloc[0, 2], ".2f"))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   -1.00
#   그림: k8_heatmap.png 를 images/10_heatmap.png 와 비교해요.
# 💡 cm.iloc[0, 2] 는 0번 줄(x), 2번 칸(반대로)의 값이에요. format(값, ".2f") 는 소수 둘째 자리 글자예요.


# =====================================================================
# 다 쳤으면 확인 문제(10_시각화_리포트_문제.py)로 가세요.
# =====================================================================
