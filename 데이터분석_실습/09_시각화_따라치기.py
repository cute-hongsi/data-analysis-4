# =====================================================================
#  09단원 따라 치기 - 가이드 K1~K8의 작은 예시를 직접 쳐 보는 손 풀기
# =====================================================================
#
#  확인 문제(09_시각화_문제.py)보다 쉬운 연습이에요.
#  가이드에서 본 예시를 내 손으로 치고, 조금씩 끊어서 실행해 봐요.
#
#  사용법
#    1) 가이드(09_시각화_가이드.md 미리보기)와 이 파일을 나란히 띄워요.
#    2) 단계마다 "쳐 볼 코드"를 보고, 그 아래 빈자리에 직접 타이핑해요. 복사하지 말고요.
#    3) 친 줄을 마우스로 골라서 Shift + Enter 를 눌러요. 아래 터미널에서 실행돼요.
#    4) 터미널에 나온 결과를 "기대 결과"와 비교해요. 똑같으면 맞게 친 거예요.
#    5) 그림은 창으로 뜨지 않고 png 파일로 저장돼요.
#       VS Code 왼쪽 탐색기에서 데이터분석_실습/outputs/09_따라치기 폴더의 png 를 클릭해서 열고,
#       "기대 결과"에 적힌 가이드 그림(데이터분석_가이드/images/09_...png)과 비교해요.
#
#  알아 둘 것
#    - 터미널은 앞에서 실행한 변수를 기억해요. 그래서 처음에는 아래 "준비 줄"부터
#      골라서 실행하고, 같은 K 안에서는 위 단계부터 순서대로 실행해요.
#    - K마다 첫 단계에서 필요한 값을 새로 만들어요. 그래서 K 하나만 골라서 해도 돼요.
#      (준비 줄은 언제나 먼저 실행해요.)
#    - for, if 처럼 들여 쓴 묶음은 for 줄부터 묶음의 마지막 줄까지 한꺼번에 골라서 실행해요.
#      묶음이 끝나면 빈 줄을 하나 두고 다음 줄(print 등)을 써요. 터미널은 빈 줄을 보고 묶음이 끝난 걸 알아요.
#      그래도 SyntaxError 가 나면, 묶음과 그다음 줄을 따로 골라 실행해요.
#    - 그리는 줄(plt.plot, plt.title, plt.bar ...)을 실행하면 터미널에
#        [<matplotlib.lines.Line2D object at 0x0000019D3A300830>]   Text(0.5, 1.0, '제목')
#      같은 줄이 찍혀요. "이런 것을 만들었어요"라는 표시라 무시해도 돼요. 0x 뒤 숫자는 매번 달라요.
#      기대 결과에는 이 줄을 적지 않았어요.
#    - 준비 줄에 plt.rcParams["font.family"] = "Malgun Gothic" 이 있어요. 그래프의 한글이 맑은 고딕으로
#      나와요 (가이드 K2). K2 의 첫 단계만 일부러 기본 글꼴로 되돌려서 네모를 봐요.
#    - ModuleNotFoundError: No module named 'matplotlib' 가 나오면
#      Ctrl + Shift + P → Python: Select Interpreter → 경로에 pythoncore-3.15-64 가 있는 것을 골라요.
#      그 파이썬에만 matplotlib·pandas 가 있어요. C:\Python315 는 없어요.
#    - 파일 전체를 ▶ 버튼으로 실행해도 돼요. 처음 상태에서는 아무것도 안 찍혀요.
# =====================================================================

# ----- 준비 줄: 맨 처음에 이 부분을 골라서 Shift + Enter 하세요 -----
# 이 부분은 준비 코드라 몰라도 돼요.
# (도구 불러오기, data 폴더 위치, 그림을 저장할 폴더로 옮기기, 한글 글꼴)
import os

import matplotlib.pyplot as plt
import pandas as pd

try:
    HERE = os.path.dirname(os.path.abspath(__file__))
except NameError:  # shortcut: Shift+Enter(터미널)로 실행하면 __file__ 이 없어서 이 컴퓨터 경로를 직접 씀, 저장소를 옮기면 고치기
    HERE = "C:/Users/lenovo/Documents/GitHub/data-analysis-4/데이터분석_실습"
DATA = os.path.join(HERE, "..", "data")
OUT = os.path.join(HERE, "outputs", "09_따라치기")
os.makedirs(OUT, exist_ok=True)
os.chdir(OUT)  # 이제부터 plt.savefig("이름.png") 하면 이 폴더에 생겨요

plt.rcParams["font.family"] = "Malgun Gothic"


# ===== K1. 첫 그래프 - 숫자 목록을 선으로 plt.plot (가이드 K1) =====

# [K1-1] 하려는 일: 측정 7번의 온도가 계속 올랐는지, print 방식으로 이웃끼리 빼 봐요.
# 쳐 볼 코드:
#   days = [1, 2, 3, 4, 5, 6, 7]
#   week_temp = [852, 854, 857, 859, 861, 864, 868]
#   gaps = []
#   for i in range(len(week_temp) - 1):
#       gaps.append(week_temp[i + 1] - week_temp[i])
#
#   print(gaps)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [2, 3, 2, 2, 3, 4]
# 💡 6개가 전부 0보다 커요. 계속 올랐어요. 다만 숫자 6개를 하나씩 읽어야 알아요.

# [K1-2] 하려는 일: 같은 7개를 선 그래프로 그려서 파일로 저장해요.
# 쳐 볼 코드:
#   plt.plot(days, week_temp)
#   plt.savefig("k1_첫그래프.png")
#   plt.close()
#   print("저장 끝")
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   저장 끝
#   그림: outputs/09_따라치기/k1_첫그래프.png 를 열어 가이드 그림 images/09_k1_week.png 와 비교해요.
#         파란 선 하나가 (1, 852)에서 (7, 868)로 한 번도 안 내려가고 올라가요.
# 💡 plt.plot 줄만으로는 아무것도 안 보여요. savefig 를 해야 파일이 생겨요.

# [K1-3] 하려는 일: x 를 안 주고 y 만 주면 x 가 무엇이 되는지 확인해요.
# 쳐 볼 코드:
#   temps = [855, 857, 860, 862, 865]
#   plt.plot(temps)
#   print(plt.gca().get_lines()[0].get_xdata().tolist())
#   plt.close()
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [0.0, 1.0, 2.0, 3.0, 4.0]
# 💡 리스트의 자리 번호(0부터)가 x 가 돼요. 둘째 줄은 "그려진 선의 x 값 꺼내 보기"예요. 외울 필요 없어요.

# [K1-4] 하려는 일: x 5개, y 3개를 plot 에 넣어 봐요.
# 쳐 볼 코드:
#   plt.plot([1, 2, 3, 4, 5], [855, 857, 860])
# ↓ 여기에 직접 쳐 보세요


# 기대 결과 (오류가 나는 게 정상이에요. 오류 메시지의 마지막 줄):
#   ValueError: x and y must have same first dimension, but have shapes (5,) and (3,)
# 💡 zip 은 남는 4, 5 를 말없이 버리지만, plot 은 멈춰 줘요.

# [K1-5] 하려는 일: 로트C 온도 열을 그대로 넣었을 때와 리스트로 바꿔 넣었을 때 x 를 비교해요.
# 쳐 볼 코드:
#   plt.close()
#   df = pd.read_csv(os.path.join(DATA, "17_열처리.csv"), encoding="utf-8-sig")
#   lot_c = df[df["배치"] == "로트C"]
#   plt.plot(lot_c["온도"])
#   xs = plt.gca().get_lines()[0].get_xdata()
#   print(xs[0], "~", xs[-1])
#   plt.close()
#   plt.plot(lot_c["온도"].tolist())
#   xs = plt.gca().get_lines()[0].get_xdata()
#   print(xs[0], "~", xs[-1])
#   plt.close()
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   30 ~ 43
#   0.0 ~ 13.0
# 💡 맨 앞 plt.close() 는 K1-4 오류로 남은 빈 도화지를 치우는 줄이에요.
#    표의 열을 넣으면 print 로 볼 때 왼쪽에 보이는 이름표(30~43)가 x 가 돼요.


# ===== K2. 한글 글꼴 - 네모를 한글로 rcParams (가이드 K2) =====

# [K2-1] 하려는 일: 기본 글꼴로 되돌린 뒤, 한글 제목을 달아 봐요.
# 쳐 볼 코드:
#   plt.rcParams["font.family"] = "DejaVu Sans"
#   plt.plot([1, 2, 3], [862, 865, 872])
#   plt.title("온도 변화")
#   plt.savefig("k2_글꼴없음.png")
#   plt.close()
# ↓ 여기에 직접 쳐 보세요


# 기대 결과 (경고 4줄. 앞에 경로나 <python-input-..> 같은 글자가 붙을 수 있어요):
#   UserWarning: Glyph 50728 (\N{HANGUL SYLLABLE ON}) missing from font(s) DejaVu Sans.
#   UserWarning: Glyph 46020 (\N{HANGUL SYLLABLE DO}) missing from font(s) DejaVu Sans.
#   UserWarning: Glyph 48320 (\N{HANGUL SYLLABLE BYEON}) missing from font(s) DejaVu Sans.
#   UserWarning: Glyph 54868 (\N{HANGUL SYLLABLE HWA}) missing from font(s) DejaVu Sans.
#   그림: k2_글꼴없음.png 를 images/09_k2_nofont.png 와 비교해요. 제목 자리에 네모 4개.
# 💡 첫 줄은 matplotlib 의 기본 글꼴(DejaVu Sans)로 되돌리는 줄이에요. 한글 모양이 없어요.

# [K2-2] 하려는 일: 경고 속 번호가 글자마다 붙은 번호인지 확인해요.
# 쳐 볼 코드:
#   for ch in "온도 변화":
#       print(ch, ord(ch))
#
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   온 50728
#   도 46020
#     32
#   변 48320
#   화 54868
# 💡 세 번째 줄은 띄어쓰기라 글자가 안 보여요. 띄어쓰기(32)는 DejaVu Sans 에 있어서 경고가 없어요.

# [K2-3] 하려는 일: 맑은 고딕으로 바꾸고 같은 그림을 다시 그려요.
# 쳐 볼 코드:
#   plt.rcParams["font.family"] = "Malgun Gothic"
#   plt.plot([1, 2, 3], [862, 865, 872])
#   plt.title("온도 변화")
#   plt.savefig("k2_글꼴있음.png")
#   plt.close()
#   print(plt.rcParams["font.family"])
# ↓ 여기에 직접 쳐 보세요


# 기대 결과 (경고 없음):
#   ['Malgun Gothic']
#   그림: k2_글꼴있음.png 를 images/09_k2_font.png 와 비교해요. 제목에 "온도 변화".

# [K2-4] 하려는 일: 음수가 있는 그래프에서 빼기 기호가 깨지는 걸 보고, 고쳐요.
# 쳐 볼 코드:
#   plt.rcParams["axes.unicode_minus"] = True
#   plt.plot([1, 2, 3], [-2, 0, 3])
#   plt.title("영하로 내려간 온도")
#   plt.savefig("k2_빼기깨짐.png")
#   plt.close()
#   plt.rcParams["axes.unicode_minus"] = False
#   plt.plot([1, 2, 3], [-2, 0, 3])
#   plt.title("영하로 내려간 온도")
#   plt.savefig("k2_빼기고침.png")
#   plt.close()
# ↓ 여기에 직접 쳐 보세요


# 기대 결과 (경고 1줄):
#   UserWarning: Glyph 8722 (\N{MINUS SIGN}) missing from font(s) Malgun Gothic.
#   그림: k2_빼기깨짐.png 는 images/09_k2_minus.png 처럼 -1, -2 앞이 네모,
#         k2_빼기고침.png 는 images/09_k2_minus_fix.png 처럼 -1, -2 가 제대로 나와요.
# 💡 첫 줄은 기본값(True)으로 확실히 돌려 두는 줄이에요. True 면 수학 빼기 기호(8722번)를 써서 깨져요.

# [K2-5] 하려는 일: 이 컴퓨터에 깔린 글꼴 이름을 모아서, 맑은 고딕과 애플고딕이 있는지 물어봐요.
# 쳐 볼 코드:
#   from matplotlib import font_manager
#   names = set()
#   for f in font_manager.fontManager.ttflist:
#       names.add(f.name)
#
#   print("Malgun Gothic" in names)
#   print("AppleGothic" in names)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과 (이 컴퓨터, 윈도우):
#   True
#   False
# 💡 실습 파일은 이걸 한 줄로 {f.name for f in font_manager.fontManager.ttflist} 라고 써요.

# [K2-6] 하려는 일: 후보 세 개 중 이 컴퓨터에 있는 첫 번째 글꼴을 골라요. (실습 파일 맨 위)
# 쳐 볼 코드:
#   for font_name in ("Malgun Gothic", "AppleGothic", "NanumGothic"):
#       if font_name in names:
#           plt.rcParams["font.family"] = font_name
#           break
#
#   print(plt.rcParams["font.family"])
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   ['Malgun Gothic']
# 💡 1바퀴에서 True 라 정하고 break 로 빠져나가요. 맥이라면 2바퀴의 AppleGothic 이 골라질 거예요.


# ===== K3. 선 여러 개와 범례 - label · legend · 색 · 선 모양 · 마커 (가이드 K3) =====

# [K3-1] 하려는 일: 1호기와 2호기의 5일 온도를 print 방식으로 같은 날끼리 찍어요.
# 쳐 볼 코드:
#   days = [1, 2, 3, 4, 5]
#   a = [855, 857, 860, 862, 865]
#   b = [858, 858, 859, 857, 858]
#   for i in range(len(days)):
#       print(days[i], a[i], b[i])
#
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   1 855 858
#   2 857 858
#   3 860 859
#   4 862 857
#   5 865 858

# [K3-2] 하려는 일: plot 을 두 번 쓰고 이름표(label)를 붙인 다음, 범례(legend)로 보여 줘요.
# 쳐 볼 코드:
#   plt.plot(days, a, label="1호기")
#   plt.plot(days, b, label="2호기")
#   print(len(plt.gca().get_lines()))
#   plt.legend()
#   plt.savefig("k3_두선.png")
#   plt.close()
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   2
#   그림: k3_두선.png 를 images/09_k3_two.png 와 비교해요. 파란 선(1호기)은 오르고, 주황 선(2호기)은 평평. 왼쪽 위 범례.

# [K3-3] 하려는 일: 색 · 선 모양 · 마커를 정해서 다시 그려요.
# 쳐 볼 코드:
#   plt.plot(days, a, color="red", linestyle="--", marker="o", label="1호기")
#   plt.plot(days, b, color="blue", marker="s", label="2호기")
#   plt.legend()
#   plt.savefig("k3_꾸미기.png")
#   plt.close()
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   그림: k3_꾸미기.png 를 images/09_k3_style.png 와 비교해요. 빨간 점선+동그라미, 파란 실선+네모.

# [K3-4] 하려는 일: label 만 쓰고 legend 를 빼면 범례가 있는지 물어봐요.
# 쳐 볼 코드:
#   plt.plot(days, a, label="1호기")
#   plt.plot(days, b, label="2호기")
#   print(plt.gca().get_legend())
#   plt.close()
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   None
# 💡 None = 범례가 없다는 뜻이에요. 오류도 경고도 없어요. label 과 legend 는 짝이에요.

# [K3-5] 하려는 일: 글자 가로축에서 09:00 이 없는 선을 먼저 그리면 칸 순서가 어떻게 되는지 봐요.
# 쳐 볼 코드:
#   plt.plot(["09:10", "09:20"], [861, 857], marker="s")
#   plt.plot(["09:00", "09:10", "09:20"], [862, 858, 859], marker="o")
#   글자들 = []
#   for t in plt.gca().get_xticklabels():
#       글자들.append(t.get_text())
#
#   print(글자들)
#   plt.savefig("t62_글자축.png")
#   plt.close()
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   ['09:10', '09:20', '09:00']
#   그림: t62_글자축.png 를 images/09_trap_xorder.png 와 비교해요. 09:00 이 맨 오른쪽, 주황 선이 되돌아가요.
# 💡 sorted 로 줄 세우면 09:00 이 맨 앞인데, 글자 가로축은 처음 나온 순서예요. 모든 시각이 든 쪽을 먼저 그려요.


# ===== K4. 읽히는 그래프 - 펴고 > 그리고 > 달고 > 찍고 > 보여준다 (가이드 K4) =====

# [K4-1] 하려는 일: 도화지 크기를 정하고 그려요. (펴고 → 그리고)
# 쳐 볼 코드:
#   days = [1, 2, 3, 4, 5]
#   temp = [855, 857, 860, 862, 865]
#   plt.figure(figsize=(8, 3))
#   plt.plot(days, temp, marker="o")
#   print(plt.gcf().get_size_inches())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [8. 3.]
# 💡 아직 저장하지 않았어요. 다음 단계에서 이 도화지에 이어서 달아요.

# [K4-2] 하려는 일: 제목 · 축 이름 · 격자를 달고 저장해요. (달고 → 찍고)
# 쳐 볼 코드:
#   plt.title("1호기 회차별 온도")
#   plt.xlabel("측정 회차")
#   plt.ylabel("온도(℃)")
#   plt.grid(True, alpha=0.3)
#   plt.savefig("k4_잘림.png")
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   그림: k4_잘림.png 를 images/09_k4_notight.png 와 비교해요. 아래쪽 "측정 회차" 글자가 반쯤 잘렸어요.
# 💡 오류도 경고도 없어요. 세로를 3 으로 납작하게 잡아서 글자 자리가 모자랐어요.

# [K4-3] 하려는 일: tight_layout 으로 자리를 정리하고 다시 저장해요.
# 쳐 볼 코드:
#   plt.tight_layout()
#   plt.savefig("k4_완성.png")
#   plt.close()
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   그림: k4_완성.png 를 images/09_k4_done.png 와 비교해요. "측정 회차"가 다 보여요.

# [K4-4] 하려는 일: figure 를 plot 뒤에 쓰면 도화지가 몇 장이 되는지 봐요. (함정 1)
# 쳐 볼 코드:
#   plt.plot([1, 2, 3], [855, 860, 862])
#   plt.figure(figsize=(8, 3))
#   print("열린 도화지:", plt.get_fignums())
#   print("지금 도화지 위의 선:", len(plt.gca().get_lines()), "개")
#   plt.close("all")
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   열린 도화지: [1, 2]
#   지금 도화지 위의 선: 0 개

# [K4-5] 하려는 일: 치운 뒤에 저장하면 어떻게 되는지 파일 크기로 비교해요. (함정 2)
# 쳐 볼 코드:
#   plt.plot([1, 2, 3], [855, 860, 862])
#   plt.savefig("k4_좋은순서.png")
#   plt.close()
#   plt.savefig("k4_나쁜순서.png")
#   plt.close()
#   print("좋은 순서:", os.path.getsize("k4_좋은순서.png"), "바이트")
#   print("나쁜 순서:", os.path.getsize("k4_나쁜순서.png"), "바이트")
# ↓ 여기에 직접 쳐 보세요


# 기대 결과 (이 컴퓨터에서. 숫자는 조금 다를 수 있어요. 나쁜 순서가 훨씬 작으면 맞아요):
#   좋은 순서: 20628 바이트
#   나쁜 순서: 2398 바이트
# 💡 k4_나쁜순서.png 를 열어 보면 백지예요. savefig 는 언제나 show(close) 앞이에요.


# ===== K5. 막대 그래프 - 항목끼리 비교하기 plt.bar (가이드 K5) =====

# [K5-1] 하려는 일: 배치별 평균 온도를 groupby 로 내서 찍고, 이름표와 값을 리스트로 꺼내요.
# 쳐 볼 코드:
#   df = pd.read_csv(os.path.join(DATA, "17_열처리.csv"), encoding="utf-8-sig")
#   temp_mean = df.groupby("배치")["온도"].mean().round(2)
#   print(temp_mean)
#   names = temp_mean.index.tolist()
#   means = temp_mean.values.tolist()
#   print(names)
#   print(means)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   배치
#   로트A    858.42
#   로트B    859.81
#   로트C    860.42
#   Name: 온도, dtype: float64
#   ['로트A', '로트B', '로트C']
#   [858.42, 859.81, 860.42]

# [K5-2] 하려는 일: 이름표와 값을 막대 그래프로 그려요.
# 쳐 볼 코드:
#   plt.bar(names, means)
#   plt.title("배치별 평균 온도")
#   plt.ylabel("온도(℃)")
#   plt.savefig("k5_막대.png")
#   plt.close()
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   그림: k5_막대.png 를 images/09_k5_plain.png 와 비교해요. 막대 세 개가 거의 같은 높이예요.

# [K5-3] 하려는 일: 로트C 만 빨강으로, 막대 위에 값을 적어요.
# 쳐 볼 코드:
#   plt.bar(names, means, color=["gray", "gray", "red"])
#   for name, value in zip(names, means):
#       plt.text(name, value, value, ha="center", va="bottom")
#
#   plt.title("배치별 평균 온도")
#   plt.ylabel("온도(℃)")
#   plt.savefig("k5_막대_강조.png")
#   plt.close()
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   그림: k5_막대_강조.png 를 images/09_k5_bar.png 와 비교해요. 로트C 만 빨강, 막대 위에 858.42 · 859.81 · 860.42.

# [K5-4] 하려는 일: 상태별 줄 수를 value_counts 로 세서 막대로 그려요.
# 쳐 볼 코드:
#   state_count = df["상태"].value_counts()
#   print(state_count.to_dict())
#   plt.bar(state_count.index, state_count.values)
#   plt.title("상태별 줄 수")
#   plt.ylabel("줄 수")
#   plt.savefig("k5_상태.png")
#   plt.close()
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   {'정상': 42, '승온': 2}
#   그림: k5_상태.png 를 images/09_k5_state.png 와 비교해요. 정상 42, 승온 2.

# [K5-5] 하려는 일: 세로축을 858~861 로 잘라 보고, 화면에 보이는 막대 길이를 계산해요. (함정)
# 쳐 볼 코드:
#   plt.bar(names, means)
#   plt.ylim(858, 861)
#   plt.title("축을 자른 그림 (858부터)")
#   plt.ylabel("온도(℃)")
#   plt.savefig("k5_축자르기.png")
#   plt.close()
#   result = []
#   for v in means:
#       result.append(round(v - 858, 2))
#
#   print(result)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [0.42, 1.81, 2.42]
#   그림: k5_축자르기.png 를 images/09_k5_ylim.png 와 비교해요. 로트C 가 로트A 의 약 6배로 보여요.
# 💡 진짜 차이는 0.23% 예요. 자르면 "858부터"를 꼭 밝혀요.


# ===== K6. 히스토그램 - 한 열이 어디에 몰렸나 plt.hist (가이드 K6) =====

# [K6-1] 하려는 일: 온도 10개를 폭 2짜리 칸 4개로 나눠 for + if 로 직접 세요. (print 방식)
# 쳐 볼 코드:
#   temps = [855, 857, 858, 858, 859, 859, 859, 860, 860, 863]
#   counts_list = [0, 0, 0, 0]
#   for t in temps:
#       if t < 857:
#           counts_list[0] = counts_list[0] + 1
#       elif t < 859:
#           counts_list[1] = counts_list[1] + 1
#       elif t < 861:
#           counts_list[2] = counts_list[2] + 1
#       else:
#           counts_list[3] = counts_list[3] + 1
#
#   print(counts_list)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [1, 3, 5, 1]

# [K6-2] 하려는 일: 같은 일을 plt.hist 로 하고, 돌려받은 경계와 개수를 찍어요.
# 쳐 볼 코드:
#   counts, edges, _ = plt.hist(temps, bins=4)
#   print("칸 경계:", edges.tolist())
#   print("칸마다 개수:", counts.tolist())
#   plt.title("온도 10개의 분포 (4칸)")
#   plt.xlabel("온도(℃)")
#   plt.ylabel("개수")
#   plt.savefig("k6_히스토그램.png")
#   plt.close()
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   칸 경계: [855.0, 857.0, 859.0, 861.0, 863.0]
#   칸마다 개수: [1.0, 3.0, 5.0, 1.0]
#   그림: k6_히스토그램.png 를 images/09_k6_hist.png 와 비교해요. 붙은 막대 4개, 높이 1 · 3 · 5 · 1.
# 💡 K6-1 의 [1, 3, 5, 1] 과 같아요. 경계에 걸린 값은 오른쪽 칸, 맨 마지막 칸만 끝값(863)까지 넣어요.

# [K6-3] 하려는 일: 글자 열(배치)을 value_counts 로 세 보고, hist 에도 넣어 봐요. (함정)
# 쳐 볼 코드:
#   df = pd.read_csv(os.path.join(DATA, "17_열처리.csv"), encoding="utf-8-sig")
#   print(df["배치"].value_counts().to_dict())
#   counts_cat, edges_cat, _ = plt.hist(df["배치"])
#   plt.close()
#   print(counts_cat.tolist())
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   {'로트A': 15, '로트B': 15, '로트C': 14}
#   [15.0, 0.0, 0.0, 0.0, 0.0, 15.0, 0.0, 0.0, 0.0, 14.0]
# 💡 오류 없이 빈 칸 7개가 끼었어요. 글자 열은 value_counts 로 세고 bar 로 그려요.

# [K6-4] 하려는 일: 진짜 온도 44개의 히스토그램(bins 기본)을 그리고, 칸마다 개수를 정수로 찍어요.
# 쳐 볼 코드:
#   counts, edges, _ = plt.hist(df["온도"])
#   plt.title("온도 분포")
#   plt.xlabel("온도(℃)")
#   plt.ylabel("개수")
#   plt.savefig("k6_온도44.png")
#   plt.close()
#   개수 = []
#   for c in counts:
#       개수.append(int(c))
#
#   print(개수, sum(개수))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   [1, 1, 0, 3, 7, 19, 9, 2, 1, 1] 44
#   그림: k6_온도44.png 를 images/09_k6_temp.png 와 비교해요. 가운데 19 가 가장 높고 양 끝에 외톨이.
# 💡 bins 를 안 주면 10칸이에요. 합계 44 가 전체 줄 수와 같은지 꼭 맞춰요.


# ===== K7. 산점도 - 두 값이 같이 움직이나 plt.scatter (가이드 K7) =====

# [K7-1] 하려는 일: 온도와 OP값 7쌍의 상관계수를 print 방식으로 구해요. (06 의 corr)
# 쳐 볼 코드:
#   temp = [853, 856, 858, 859, 860, 862, 865]
#   op = [95, 88, 80, 70, 62, 40, 10]
#   print(round(pd.Series(temp).corr(pd.Series(op)), 3))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   -0.96

# [K7-2] 하려는 일: 같은 7쌍을 산점도로 찍고, OP값 80 에 가로 기준선을 그어요.
# 쳐 볼 코드:
#   plt.scatter(temp, op)
#   plt.title("온도와 OP값")
#   plt.xlabel("온도(℃)")
#   plt.ylabel("OP값(%)")
#   plt.axhline(y=80, color="red", linestyle="--")
#   plt.savefig("k7_산점도.png")
#   plt.close()
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   그림: k7_산점도.png 를 images/09_k7_scatter.png 와 비교해요. 점 7개가 오른쪽 아래로, 빨간 점선이 80 높이.

# [K7-3] 하려는 일: 그림에서 본 "기준선 위의 점"을 for + if 로 다시 세요.
# 쳐 볼 코드:
#   위쪽 = []
#   for v in op:
#       if v >= 80:
#           위쪽.append(v)
#
#   print("기준선(80) 이상인 점:", len(위쪽), "개")
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   기준선(80) 이상인 점: 3 개
# 💡 그림에서 위 2개 + 딱 걸친 1개(858, 80)와 같아요.

# [K7-4] 하려는 일: 진짜 44줄을 scatter 대신 plot 으로 그려 봐요. (함정)
# 쳐 볼 코드:
#   df = pd.read_csv(os.path.join(DATA, "17_열처리.csv"), encoding="utf-8-sig")
#   plt.plot(df["온도"], df["OP값"])
#   plt.title("plot 으로 그린 관계 - 엉킴")
#   plt.savefig("k7_엉킴.png")
#   plt.close()
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   그림: k7_엉킴.png 를 images/09_k7_tangle.png 와 비교해요. 선이 그물처럼 엉켜요.

# [K7-5] 하려는 일: 상태를 색 이름으로 바꿔(map) 점 색으로 써요.
# 쳐 볼 코드:
#   color_map = df["상태"].map({"정상": "blue", "승온": "red"})
#   print(color_map.value_counts().to_dict())
#   plt.scatter(df["온도"], df["OP값"], color=color_map, alpha=0.6)
#   plt.title("온도와 OP값 - 상태별 색")
#   plt.xlabel("온도(℃)")
#   plt.ylabel("OP값(%)")
#   plt.savefig("k7_색산점도.png")
#   plt.close()
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   {'blue': 42, 'red': 2}
#   그림: k7_색산점도.png 를 images/09_k7_color.png 와 비교해요. 빨간 점 2개가 맨 왼쪽 위.
# 💡 {'blue': 42, 'red': 2} 가 상태 개수 {'정상': 42, '승온': 2} 와 같은지 맞춰 봐요.


# ===== K8. 한 장에 여러 칸 - subplot (가이드 K8) =====

# [K8-1] 하려는 일: 도화지를 1행 2열로 나누고 왼쪽 칸에 선을 그려요.
# 쳐 볼 코드:
#   plt.figure(figsize=(8, 3))
#   plt.subplot(1, 2, 1)
#   plt.plot([1, 2, 3], [855, 860, 858], marker="o")
#   plt.title("왼쪽 칸 - 선")
#   print("칸 개수:", len(plt.gcf().axes))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   칸 개수: 1

# [K8-2] 하려는 일: 오른쪽 칸을 골라 막대를 그려요.
# 쳐 볼 코드:
#   plt.subplot(1, 2, 2)
#   plt.bar(["A", "B"], [3, 5])
#   plt.title("오른쪽 칸 - 막대")
#   print("칸 개수:", len(plt.gcf().axes))
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   칸 개수: 2

# [K8-3] 하려는 일: 전체 제목을 달고, 겹침을 정리하고, 저장해요.
# 쳐 볼 코드:
#   plt.suptitle("한 장에 두 그래프")
#   plt.tight_layout()
#   plt.savefig("k8_두칸.png")
#   plt.close()
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   그림: k8_두칸.png 를 images/09_k8_subplot.png 와 비교해요. 왼쪽 선, 오른쪽 막대, 맨 위 전체 제목.

# [K8-4] 하려는 일: 칸 번호를 0 부터 세면 어떻게 되는지 봐요.
# 쳐 볼 코드:
#   plt.subplot(2, 2, 0)
# ↓ 여기에 직접 쳐 보세요


# 기대 결과 (오류가 나는 게 정상이에요. 오류 메시지의 마지막 줄):
#   ValueError: num must be an integer with 1 <= num <= 4, not 0
# 💡 칸 번호는 1부터예요. 2행 2열이면 1 2 / 3 4.

# [K8-5] 하려는 일: 제목 두 개를 칸을 다 만든 뒤 끝에 몰아 쓰면 어느 칸에 붙는지 봐요. (함정)
# 쳐 볼 코드:
#   plt.close("all")
#   plt.figure(figsize=(8, 3))
#   plt.subplot(1, 2, 1)
#   plt.plot([1, 2, 3], [855, 860, 858])
#   plt.subplot(1, 2, 2)
#   plt.bar(["A", "B"], [3, 5])
#   plt.title("왼쪽 칸 - 선")
#   plt.title("오른쪽 칸 - 막대")
#   제목들 = []
#   for ax in plt.gcf().axes:
#       제목들.append(ax.get_title())
#
#   print(제목들)
#   plt.close()
# ↓ 여기에 직접 쳐 보세요


# 기대 결과:
#   ['', '오른쪽 칸 - 막대']
# 💡 두 title 모두 지금 고른 2번 칸에 들어갔어요. title 은 그 칸의 subplot 바로 다음에 써요.


# =====================================================================
# 다 쳤으면 확인 문제(09_시각화_문제.py)로 가세요.
# =====================================================================
