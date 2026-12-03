# =====================================================================
#  05단원 확인 문제 - 정답
# =====================================================================
#  먼저 05_Pandas_고르기_정렬_합치기_문제.py 를 스스로 풀어 본 다음에 여세요.
#  이 파일을 실행하면 모든 문제의 정답 결과가 찍혀요:
#      py 데이터분석_실습/05_Pandas_고르기_정렬_합치기_정답.py
# =====================================================================

import os

import pandas as pd

# 이 파일이 어디서 실행되든 한 칸 위의 data 폴더를 찾아요
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")

shot = pd.read_csv(os.path.join(DATA, "13_diecasting_shot.csv"), encoding="utf-8-sig")
master = pd.read_csv(os.path.join(DATA, "13_diecasting_master.csv"), encoding="utf-8-sig")
small = pd.read_csv(os.path.join(DATA, "13_diecasting_small.csv"), encoding="utf-8-sig")


# ---------------------------------------------------------------------
# 문제 1. 결과 예측하기 - loc 과 iloc 의 끝
# ---------------------------------------------------------------------
print("[문제 1]")
t = pd.DataFrame({"샷": [11, 12, 13, 14, 15]})
print(len(t.loc[1:3]))
print(len(t.iloc[1:3]))
print(t.loc[2, "샷"])
print(t.iloc[-1]["샷"])
# 해설
#   t.loc[1:3]      이름표 1부터 3까지 "끝 포함" -> 이름표 1, 2, 3 -> 3줄
#   t.iloc[1:3]     1번째부터 3번째 "앞까지" -> 위치 1, 2 -> 2줄 (파이썬 리스트 자르기와 같아요)
#   t.loc[2, "샷"]   이름표 2인 줄의 샷 -> 13 (0, 1, 2 로 세면 세 번째 줄)
#   t.iloc[-1]      맨 뒤 줄. 음수 번호는 iloc 만 돼요 -> 15


# ---------------------------------------------------------------------
# 문제 2. 위에서 7~12번째 줄 고르기 - iloc 과 loc 으로 한 번씩
# ---------------------------------------------------------------------
print("[문제 2]")
by_pos = small.iloc[6:12, [0, 5]]
by_name = small.loc[6:11, ["샷", "비스킷두께"]]
print(len(by_pos), "줄 /", by_pos["샷"].tolist())
print("두 결과가 같나:", by_pos.equals(by_name))
# 해설
#   "7번째" 는 사람이 1부터 센 말이에요. 파이썬은 0부터 세니까 위치 6 이에요.
#   iloc 은 끝을 빼니 6:12 -> 위치 6~11 (6줄). 열 번호는 샷 0, 비스킷두께 5.
#   loc 은 끝을 넣으니 6:11 이에요. 같은 6줄인데 적는 끝 숫자가 달라요 (함정 ①).


# ---------------------------------------------------------------------
# 문제 3. 거른 표의 첫 줄
# ---------------------------------------------------------------------
print("[문제 3]")
caution = small[small["품질등급"] == "주의"]
print("이름표:", caution.index.tolist())
print("첫 줄의 샷:", caution.iloc[0]["샷"])
renum = caution.reset_index(drop=True)
print("다시 매긴 이름표:", renum.index.tolist())
print("다시 매긴 뒤 loc[0] 의 샷:", renum.loc[0, "샷"])
# 해설
#   거르면 원래 이름표(2, 7, 12 ...)가 그대로 따라와요. 0 이 없어서 caution.loc[0] 은 KeyError 예요.
#   "표의 첫 줄" 은 언제나 iloc[0] 으로 꺼내요.
#   reset_index(drop=True) 로 0, 1, 2 ... 를 다시 매기면 그때는 loc[0] 도 첫 줄이에요.


# ---------------------------------------------------------------------
# 문제 4. 조건으로 나눠 세고 검산하기
# ---------------------------------------------------------------------
print("[문제 4]")
high = shot["주조압력"] >= 1000
low = shot["주조압력"] < 1000
blank = shot["주조압력"].isna()
print("1000 이상:", int(high.sum()), "/ 1000 미만:", int(low.sum()), "/ 빈 칸:", int(blank.sum()))
print("셋을 더하면:", int(high.sum() + low.sum() + blank.sum()), "/ 전체:", len(shot))
print("~ 로 뒤집어 센 '1000 이상이 아닌' 줄:", int((~high).sum()))
# 해설
#   빈 칸(NaN)은 ">= 1000" 에도 "< 1000" 에도 False 예요. 그래서 이상 + 미만 = 186 으로 200 이 안 돼요.
#   빈 칸 14 를 더해야 200 이 맞아요.
#   ~high 는 high 의 True/False 를 뒤집어요. 빈 칸 줄은 high 에서 False 였으니 뒤집으면 True 가 돼요.
#   그래서 "미만 83" 이 아니라 83 + 14 = 97 이 나와요. 어느 쪽으로 셌는지 꼭 밝혀야 해요.


# ---------------------------------------------------------------------
# 문제 5. 조건 두 개 엮기 - & 와 isin
# ---------------------------------------------------------------------
print("[문제 5]")
cond = (shot["설비ID"] == "DIE-B-02") & (shot["품질등급"].isin(["불량", "주의"]))
picked = shot.loc[cond, ["샷", "품질등급", "형체력"]]
print(len(picked), "줄")
print(picked.to_string())
cond_or = (shot["설비ID"] == "DIE-B-02") & (
    (shot["품질등급"] == "불량") | (shot["품질등급"] == "주의")
)
print("| 로 쓴 것과 같나:", cond.equals(cond_or))
# 해설
#   조건마다 괄호를 씌우고 & 로 엮어요. and 를 쓰면 ValueError, 괄호를 빼면 TypeError 예요.
#   isin(["불량", "주의"]) 는 "불량 이거나 주의" 를 한 번에 써요. | 두 개로 쓴 것과 결과가 같아요.
#   loc[조건, [열 목록]] 으로 줄 거르기와 열 고르기를 한 번에 했어요.


# ---------------------------------------------------------------------
# 문제 6. 결과 예측하기 - 빈 칸이 있는 정렬
# ---------------------------------------------------------------------
print("[문제 6]")
p = pd.DataFrame({"샷": [1, 2, 3, 4], "두께": [12.0, None, 9.0, 15.0]})
print(p.sort_values("두께")["샷"].tolist())
print(p.sort_values("두께", ascending=False)["샷"].tolist())
print(int((p["두께"] > 10).sum()), int((p["두께"] <= 10).sum()))
# 해설
#   작은 순: 9.0(샷3) -> 12.0(샷1) -> 15.0(샷4) -> 빈 칸(샷2)
#   큰 순  : 15.0(샷4) -> 12.0(샷1) -> 9.0(샷3) -> 빈 칸(샷2)
#   빈 칸은 작은 순이든 큰 순이든 늘 맨 뒤예요 (na_position 기본값 "last").
#   > 10 은 12, 15 두 개 / <= 10 은 9 하나. 빈 칸은 어느 쪽에도 안 들어가서 2 + 1 = 3 이에요.


# ---------------------------------------------------------------------
# 문제 7. 제일 큰 값 3개 - nlargest 와 정렬 꼬리
# ---------------------------------------------------------------------
print("[문제 7]")
top3 = shot.nlargest(3, "주조압력")
print(top3[["샷", "설비ID", "주조압력"]].to_string())
tail3 = shot.sort_values("주조압력")["주조압력"].tail(3).tolist()
print("작은 순으로 세운 뒤 tail(3):", tail3)
# 해설
#   nlargest(3, "주조압력") 은 "큰 것 3개" 를 바로 뽑아요. 빈 칸은 알아서 빼요.
#   작은 순으로 세운 표의 꼬리(tail)는 제일 큰 값 자리 같지만, 빈 칸 14줄이 맨 뒤로 몰려 nan 만 나와요.
#   "제일 큰 것" 은 max() 나 nlargest() 로 물어요 (함정 ④).


# ---------------------------------------------------------------------
# 문제 8. 두 달 치 로그 쌓기 - concat
# ---------------------------------------------------------------------
print("[문제 8]")
jan = small.iloc[:15]
feb = small.iloc[15:].reset_index(drop=True)
stacked = pd.concat([jan, feb])
print("그냥 쌓으면:", stacked.shape, "/ 위치 13~16 의 이름표:", stacked.index.tolist()[13:17])
print("이름표 0 인 줄 수:", len(stacked.loc[[0]]))
fixed = pd.concat([jan, feb], ignore_index=True)
print("ignore_index=True:", fixed.shape, "/ 위치 13~16 의 이름표:", fixed.index.tolist()[13:17])
print("small 과 같나:", fixed.equals(small))
# 해설
#   feb 는 따로 읽은 파일처럼 이름표가 0 부터 시작해요. 그냥 쌓으면 이름표 0 이 jan 과 feb 에 하나씩, 두 줄이에요.
#   그러면 loc[0] 이 한 줄이 아니라 두 줄을 줘요. 이름표는 자리가 아니라 이름표라서 겹칠 수 있어요.
#   ignore_index=True 를 주면 0 ~ 29 로 다시 매겨져서 원래 small 과 똑같아져요 (True).
#   loc[[0]] 처럼 대괄호를 두 겹 쓰면 결과가 늘 표라서 len() 으로 줄 수를 셀 수 있어요.


# ---------------------------------------------------------------------
# 문제 9. 작은 표에 설비 대장 붙이기 (도전) - merge
# ---------------------------------------------------------------------
print("[문제 9]")
inner = pd.merge(small, master, on="설비ID", how="inner")
left = pd.merge(small, master, on="설비ID", how="left", indicator=True)
print("inner:", inner.shape, "/ left:", left.drop(columns=["_merge"]).shape)
alone = left["_merge"] == "left_only"
print("짝 못 찾은 줄:", int(alone.sum()), "/ 설비:", left.loc[alone, "설비ID"].unique().tolist())
print("담당반별:", left["담당반"].value_counts(dropna=False).to_dict())
print("도입연도 dtype - 대장:", master["도입연도"].dtype, "/ left 뒤:", left["도입연도"].dtype)
print("검산 - inner + 짝 못 찾은 줄 == small 줄 수:", len(inner) + int(alone.sum()) == len(small))
# 해설
#   inner 는 양쪽에 다 있는 설비만 남겨요. 대장에 없는 DIE-C-01 9줄이 사라져서 21줄이에요.
#   left 는 왼쪽(small) 줄을 다 남겨요. 30줄 그대로이고, DIE-C-01 줄의 대장 칸은 빈 칸(NaN)이 돼요.
#   열 수 12 = small 8 + 대장 5 - 겹치는 키 1.
#   value_counts(dropna=False) 라야 빈 칸(nan)까지 세요. 빼면 1반 + 2반 = 21 로 30 이 안 돼요.
#   빈 칸이 생긴 정수 열은 실수 열이 돼요. 그래서 도입연도가 int64 -> float64 (2018 -> 2018.0) (함정 ⑥).
#   21 + 9 = 30. 붙인 다음에는 줄 수를 세어 맞춰 봐요.
