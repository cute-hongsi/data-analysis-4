# 05. Pandas - 고르기·정렬·합치기 - 학습 가이드

> 📖 이 파일은 미리보기로 보세요. 지금 `**`, `<details>` 같은 기호가 보인다면 편집 화면이에요.
> - 나란히 보기(추천): `Ctrl + K` 를 눌렀다 떼고 `V` → 오른쪽에 미리보기가 열려요. 왼쪽 줄 번호는 질문할 때 쓰세요.
> - 미리보기만 보기: `Ctrl + Shift + V`

> 실습 파일: [`../데이터분석/05_Pandas_고르기_정렬_합치기.py`](../데이터분석/05_Pandas_고르기_정렬_합치기.py)
> 교재 단원: 13단원 (파일 번호 05 + 8)
> 예상 시간: 5~6시간 (세 번에 나눠요. 1회차 0~4번 + 실습 ①, 2회차 5~12번 + 실습 ②, 3회차 13~20번 + 실습 ③)

---

## 오늘 꼭 가져갈 3가지

이 단원이 끝났을 때 아래 세 문장을 내 말로 설명할 수 있으면 성공이에요. 실습 파일 맨 위에 적힌 "기억할 문장 셋"과 같아요.

1. **이름표로 고를 때는 `loc`, 자리 번호로 고를 때는 `iloc`.** 같은 `0:5`라도 `loc`은 끝을 넣고 `iloc`은 끝을 빼요.
2. **조건 두 개는 `&`로 엮고, 조건마다 괄호를 씌워요.** `(조건1) & (조건2)`예요. `and`를 쓰면 오류가 나요.
3. **고르거나 합친 다음에는 줄 수를 세요.** 이 단원의 함정 8개 중 7개는 오류 없이 숫자만 틀려요.

나머지는 이 세 가지를 보여 주기 위한 장면이에요. 처음엔 다 이해하지 못해도 괜찮아요.

---

## 이 단원의 이야기 (5분)

04에서는 표를 열고, 열 이름으로 **열**을 꺼내고, 구조를 봤어요. 이 단원은 다이캐스팅 설비(녹인 금속을 틀에 세게 밀어 넣어 부품을 찍는 기계)의 기록 표로 **줄**을 다뤄요.

```
① 표 셋을 연다 - 로그 200줄, 설비 대장 5줄, 작은 표 30줄 (0번)
  ↓
② 원하는 줄·열을 고른다 - loc(이름표) / iloc(자리 번호) (1~3번, K1·K2)
  ↓
③ 거른 표의 이름표가 띄엄띄엄해진다 (4번, 실습 ①, K5)
  ↓
④ 조건으로 거른다 - "형체력 300 넘는 줄만", "불량이면서 두께 15 넘는 줄만" (5~9번, K3·K4)
  ↓
⑤ 줄을 세운다 - 큰 값부터, 작은 값부터 (10~12번, 실습 ②, K6)
  ↓
⑥ 두 표를 옆으로 붙인다 - 로그 + 설비 대장 (13~18번, K7)
  ↓
⑦ 표를 위아래로 쌓는다 - 앞 3줄 + 뒤 2줄 (19번, K8)
  ↓
⑧ 붙이고 · 거르고 · 세우고 · 세어서 검산한다 (실습 ③)
```

그리고 매번 **"줄 수가 맞나?"** 를 세요. 06~11단원은 여기서 배운 도구를 설명 없이 써요.

---

## 시작하기 전에

### 이 가이드로 공부하는 법

- **04를 끝까지 보고 오세요.** 이 단원은 04의 `pd.DataFrame({...})`(표 만들기), `df["열"]`(열 꺼내기), `pd.read_csv`, `shape`·`index`, `isna()`, `value_counts`, `to_csv(index=False)`를 계속 써요.
- **01의 "리스트 안의 리스트"와 for·if도 계속 나와요.** K마다 같은 일을 01 방식으로 먼저 해 보고, 그다음 pandas로 해요. 02·03의 NumPy가 더 가까우면 그것도 같이 보여 줘요.
- **이 가이드만 읽어도 돼요.** 실습 파일(`../데이터분석/05_Pandas_고르기_정렬_합치기.py`)을 열거나 따라 칠 필요는 없어요. 섹션별 내용과 결과는 아래 **"실습 파일 내용 정리"** 에 모아 뒀어요.
- 손으로 쳐 보고 싶으면 **`데이터분석_실습/05_Pandas_따라치기.py`** 를 이 가이드와 나란히 띄우고 K마다 따라 쳐요. 쓰는 법은 그 파일 맨 위에 있어요.
- 다 읽었으면 확인 문제 **`데이터분석_실습/05_Pandas_고르기_정렬_합치기_문제.py`** 를 풀어요. 푸는 법은 [00_시작하기의 "확인 문제 푸는 법"](00_시작하기.md#확인-문제-푸는-법)에 있어요.

### 맨 위 줄들 - `import`, `dp()`, 저장 폴더

실습 파일 맨 위는 이렇게 생겼어요 (설명 주석은 줄였어요).

```python
import os
import pandas as pd

def dp(name):
    here = os.path.dirname(os.path.abspath(__file__))
    for c in (os.path.join("data", name),
              os.path.join(here, "data", name),
              os.path.join(here, "..", "data", name)):
        if os.path.exists(c):
            return c
    return os.path.join("data", name)

SHOT = dp("13_diecasting_shot.csv")
MASTER = dp("13_diecasting_master.csv")
SMALL = dp("13_diecasting_small.csv")

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs", "05_Pandas")
os.makedirs(OUT, exist_ok=True)
```

| 줄 | 왜 있어요 |
|---|---|
| `import os` | 파일 경로를 다루려고요 (01부터 써 온 것) |
| `import pandas as pd` | 표를 다루려고요 (04와 같아요). 이 파일은 **NumPy를 불러오지 않아요.** 쓰는 도구가 전부 pandas 안에 있어서예요 |
| `def dp(name):` | 어느 폴더에서 실행해도 data 폴더를 찾게 해요. 후보 경로 세 개를 차례로 보고 있는 것을 돌려줘요. 01~04의 `dp()`와 같아요 |
| `SHOT`, `MASTER`, `SMALL` | 오늘 쓰는 파일 세 개의 경로 |
| `OUT = ...` | 실습 ②·③에서 결과 CSV를 저장할 폴더 경로 (`데이터분석/outputs/05_Pandas`) |
| `os.makedirs(OUT, exist_ok=True)` | 그 폴더를 미리 만들어요. `exist_ok=True` = 이미 있어도 오류 내지 마 |

이 가이드의 예시는 `dp()` 대신 03처럼 짧은 `DATA` 한 줄로 data 폴더를 찾아요.

```python
import os
import pandas as pd

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
print(os.path.exists(os.path.join(DATA, "13_diecasting_shot.csv")))
```

결과 (`데이터분석` 또는 `데이터분석_실습` 폴더 안의 파일로 실행했을 때):

```
True
```

`True`면 파일을 찾은 거예요. 터미널에서 Shift + Enter로 한 줄씩 실행하면 `__file__`이 없어서 이 줄이 오류가 나요. 따라치기 파일은 그 경우를 미리 처리해 뒀어요.

### 같은 표를 두 가지로 들고 시작해요 - 01의 `rows`, 04의 `df`

K1~K5는 아래 4줄짜리 표 하나로 계속 연습해요. 이 표를 **01 방식(리스트 안의 리스트)** 과 **04 방식(DataFrame)** 두 가지로 만들어 둬요.

**01 방식 - 줄 하나가 작은 리스트 (01 K1)**

```python
rows = [
    ["A", 250, "양품"],
    ["B", 310, "불량"],
    ["A", 270, "양품"],
    ["C", 330, "주의"],
]
print(len(rows))
print(rows[1])
```

결과:

```
4
['B', 310, '불량']
```

열 이름은 리스트 안에 없어서 내가 기억해요. 0번 칸 = 설비, 1번 칸 = 형체력, 2번 칸 = 등급.

**04 방식 - `pd.DataFrame({...})` (04 K1)**

```python
df = pd.DataFrame({
    "설비": ["A", "B", "A", "C"],
    "형체력": [250, 310, 270, 330],
    "등급": ["양품", "불량", "양품", "주의"],
})
print(df)
print(df.shape)
```

결과:

```
  설비  형체력  등급
0  A  250  양품
1  B  310  불량
2  A  270  양품
3  C  330  주의
(4, 3)
```

| 알고 싶은 것 | 01 방식 (`rows`) | 04 방식 (`df`) |
|---|---|---|
| 줄 수 | `len(rows)` → 4 | `df.shape[0]` 또는 `len(df)` → 4 |
| 열 이름 | 내가 기억 (0번 = 설비 ...) | 맨 위 줄에 적혀 있음 |
| 형체력 열 전체 | for로 `row[1]`을 모으기 | `df["형체력"]` |

04에서 쓰던 두 가지를 다시 봐요.

```python
print(df["형체력"].tolist())
print(df.index.tolist())
```

결과:

```
[250, 310, 270, 330]
[0, 1, 2, 3]
```

- `.tolist()`는 Series(표에서 꺼낸 열 하나)를 파이썬 리스트로 바꿔요. 화면에 짧게 찍을 때 계속 써요.
- `df.index`는 표 왼쪽의 `0 1 2 3`, **인덱스(이름표)** 예요. 지금은 0부터 차례라서 `rows`의 자리 번호와 똑같아 보여요. **둘이 달라지는 순간**이 이 단원의 함정 ②예요 (K5).

실습 파일은 종류를 확인할 때 `type(값).__name__`을 자주 써요.

```python
print(type(df).__name__)
print(type(df["형체력"]).__name__)
```

결과:

```
DataFrame
Series
```

`type(값)`은 값의 종류이고, 뒤에 `.__name__`을 붙이면 종류 이름 글자만 나와요.

### 실습 파일에 자주 나오는 `.to_string()`

```python
print(df.to_string(index=False))
```

결과:

```
설비  형체력 등급
 A  250 양품
 B  310 불량
 A  270 양품
 C  330 주의
```

- `.to_string()`은 표를 **줄이지 않고 전부** 글자로 바꿔요. 200줄 표를 그냥 `print`하면 가운데가 `...`으로 줄어서, 실습 파일은 보여 줄 부분만 고른 뒤 `.to_string()`을 붙여요.
- `index=False`는 왼쪽 이름표를 빼고 찍어요.
- 실습 파일의 `"%.2f" % 값` 같은 `%` 서식은 [03 가이드](03_NumPy_센서데이터와_이상탐지_가이드.md)의 "시작하기 전에 - 실습 파일에 자주 나오는 `%` 서식"에 표로 정리돼 있어요.

### 오늘 쓰는 데이터

세 파일 모두 `data` 폴더에 있어요. 실습 파일은 차례로 `shot`, `master`, `small`이라는 변수에 담아요.

| 변수 | 파일 | 크기 | 무엇인가요 |
|---|---|---|---|
| `shot` (로그) | `13_diecasting_shot.csv` | 200줄 8열 | 부품을 한 번 찍을 때마다 한 줄. **빈 칸 70개** |
| `master` (설비 대장) | `13_diecasting_master.csv` | 5줄 5열 | 설비마다 한 줄. 잘 안 바뀌는 고정 정보 |
| `small` (작은 표) | `13_diecasting_small.csv` | 30줄 8열 | `shot`과 열이 같고 빈 칸이 없어요. 눈으로 세기 좋아요 |

```python
import os
import pandas as pd

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
shot = pd.read_csv(os.path.join(DATA, "13_diecasting_shot.csv"), encoding="utf-8-sig")
master = pd.read_csv(os.path.join(DATA, "13_diecasting_master.csv"), encoding="utf-8-sig")
small = pd.read_csv(os.path.join(DATA, "13_diecasting_small.csv"), encoding="utf-8-sig")
print(shot.shape, master.shape, small.shape)
```

결과:

```
(200, 8) (5, 5) (30, 8)
```

`encoding="utf-8-sig"`는 파일 맨 앞의 숨은 글자(BOM)가 있으면 떼고 읽어요 (01·04).

`small`의 앞 4줄이에요. `shot`도 열이 같아요.

```python
print(small.head(4))
```

결과:

```
   샷      설비ID  실린더압력    주조압력  사이클타임  비스킷두께    형체력 품질등급
0  1  DIE-B-02  214.0  1037.0   20.7   10.0  258.0   양품
1  2  DIE-C-01  217.0  1052.0   20.7   11.0  257.0   양품
2  3  DIE-A-02  215.0  1040.0   20.7   21.0  253.0   주의
3  4  DIE-B-01  214.0  1037.0   20.8   11.0  254.0   양품
```

로그의 빈 칸 70개가 어디 있는지 열마다 세어 봐요 (04 K5).

```python
print(shot.isna().sum())
```

결과:

```
샷         0
설비ID      0
실린더압력    14
주조압력     14
사이클타임    14
비스킷두께    14
형체력      14
품질등급      0
dtype: int64
```

숫자 열 다섯 개에 14개씩, 14 × 5 = 70이에요. 실습 파일 주석에 따르면 **같은 14줄이 통째로** 비어 있어요. 샷 번호·설비ID·품질등급은 비어 있지 않아요.

설비 대장 `master`는 5줄이라 전부 보여 줄게요.

| 설비ID | 라인 | 도입연도 | 정격형체력 | 담당반 |
|---|---|---|---|---|
| DIE-A-01 | A | 2018 | 280 | 1반 |
| DIE-A-02 | A | 2019 | 280 | 1반 |
| DIE-B-01 | B | 2020 | 320 | 2반 |
| DIE-B-02 | B | 2021 | 320 | 2반 |
| DIE-D-01 | D | 2024 | 350 | 3반 |

- **샷** = 금속을 한 번 밀어 넣는 것. 샷마다 한 줄이에요.
- **형체력** = 틀을 닫고 버티는 힘(ton). **정격형체력** = 설비가 버티도록 설계된 힘이에요. 형체력은 로그에, 정격형체력은 대장에 있어서 **두 표를 붙여야** 비교할 수 있어요 (K7, 13번).
- **키(key)** = 두 표를 붙일 때 짝을 맞추는 열이에요. 여기서는 `설비ID`예요.
- ⚠️ **어긋남이 하나씩 있어요.** 로그에는 `DIE-C-01`이 있는데 대장에는 없어요. 대장에는 `DIE-D-01`이 있는데 로그에는 없어요. 이 어긋남이 14·15번 섹션의 함정을 만들어요.
- 단위는 실습 파일 주석 기준으로 압력 bar · 형체력 ton · 사이클타임 초 · 비스킷두께 mm예요.

열 번호 (`iloc`에서 번호로 고를 때 써요):

| 번호 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| `shot`, `small` | 샷 | 설비ID | 실린더압력 | 주조압력 | 사이클타임 | 비스킷두께 | 형체력 | 품질등급 |

---

## 핵심 코드 풀어 보기

실습 파일 3000줄에서 계속 반복되는 코드 모양은 8개예요. K1~K8 모두 03과 같은 순서로 봐요.

1. **하려는 일** - 표로 무엇을 하고 싶은지 한 문장
2. **이전 방식** - 01의 리스트·for·if로 해 보고 결과를 봐요 (필요하면 02·03의 NumPy, 04의 pandas도)
3. **pandas 방식** - 같은 일을 이번 단원 도구로 해 보고 결과를 봐요
4. **나란히 비교** - 무엇이 무엇으로 바뀌었는지 표로 봐요
5. **따라가기** - 한 바퀴씩(for), 한 줄씩(표) 따라가요
6. **실습 파일의 진짜 코드** - 실습 파일에서 그 모양이 어떻게 나오는지 봐요

코드 칸 하나에는 새로 배우는 것이 하나만 있어요. 적힌 결과는 전부 실제로 실행해서 나온 거예요 (pandas 3.1.1).

> 💡 **같은 K 안의 코드 칸은 이어서 실행한 결과예요.** 앞 칸에서 만든 변수를 뒤 칸에서 그대로 써요. 한 칸만 따로 실행해 보고 싶으면, 그 K의 앞 칸들을 같이 붙여 넣어요.

> 💡 오류가 나는 칸의 결과는 **오류 메시지의 마지막 줄**만 적었어요. 실제 화면에는 그 위에 `Traceback ...`으로 시작하는 몇 줄이 더 나와요.

### K1. `loc` - 이름표로 줄·열 고르기

**하려는 일 ①:** 표에서 **줄 하나**를 꺼내고 싶어요. 두 번째 줄(설비 B)이요.

먼저 "시작하기 전에"의 두 표를 다시 만들어요.

```python
import pandas as pd

rows = [
    ["A", 250, "양품"],
    ["B", 310, "불량"],
    ["A", 270, "양품"],
    ["C", 330, "주의"],
]
df = pd.DataFrame({
    "설비": ["A", "B", "A", "C"],
    "형체력": [250, 310, 270, 330],
    "등급": ["양품", "불량", "양품", "주의"],
})
```

**01 방식 - 리스트의 `[번호]`**

```python
print(rows[1])
```

결과:

```
['B', 310, '불량']
```

**04 방식으로 해 보면 - `df[1]`은 안 돼요**

```python
print(df[1])
```

결과 (오류 메시지의 마지막 줄):

```
KeyError: 1
```

04에서 `df["형체력"]`처럼 대괄호 한 겹은 **열 이름**을 찾았어요. 그래서 `df[1]`은 "이름이 1인 열"을 찾다가 없어서 멈춰요. 줄을 꺼내려면 줄을 찾는 도구가 따로 필요해요.

**pandas 방식 - `df.loc[1]`**

```python
print(df.loc[1])
```

결과:

```
설비       B
형체력    310
등급      불량
Name: 1, dtype: object
```

- 줄 하나를 꺼내면 **세로로 선 Series**가 돼요. 왼쪽이 열 이름, 오른쪽이 값이에요.
- 마지막 줄의 `Name: 1`은 "이름표가 1인 줄"이라는 뜻이에요. `dtype: object`는 글자와 숫자가 섞여서 나온 종류예요.
- `loc`에 넣은 1은 **이름표**예요. 표 왼쪽의 `0 1 2 3` 중 1을 찾았어요. `loc`은 이름표로 찾는 도구예요.
- 괄호 `( )`가 아니라 **대괄호 `[ ]`** 를 써요.

---

**하려는 일 ②:** **줄 여러 개**를 꺼내고 싶어요. 설비 A인 0번과 2번 줄이요.

**01 방식**

```python
print([rows[0], rows[2]])
```

결과:

```
[['A', 250, '양품'], ['A', 270, '양품']]
```

**pandas 방식 - 이름표를 목록으로**

```python
print(df.loc[[0, 2]])
```

결과:

```
  설비  형체력  등급
0  A  250  양품
2  A  270  양품
```

대괄호가 두 겹이에요. 바깥 `[ ]`는 `loc`의 대괄호, 안쪽 `[0, 2]`는 이름표 목록이에요. 04의 `df[["설비", "등급"]]`(열 목록)과 같은 모양이에요. 목록을 주면 **표(DataFrame)** 가 나와요.

---

**하려는 일 ③:** 이름표 0~2 줄에서 **설비·등급 열만** 꺼내고 싶어요.

**01 방식 - 줄을 자르고, 줄마다 필요한 칸만 담기**

```python
picked = []
for row in rows[0:3]:                  # 0, 1, 2번 줄
    picked.append([row[0], row[2]])    # 0번 칸(설비)과 2번 칸(등급)만
print(picked)
```

결과:

```
[['A', '양품'], ['B', '불량'], ['A', '양품']]
```

**pandas 방식 - `df.loc[줄, 열]`**

```python
print(df.loc[0:2, ["설비", "등급"]])
```

결과:

```
  설비  등급
0  A  양품
1  B  불량
2  A  양품
```

- 쉼표 앞이 줄, 뒤가 열이에요. 02 K5의 `[행, 열]`과 같은 순서예요.
- 01 방식은 `rows[0:3]`으로 3줄을 잘랐는데, `loc`은 `0:2`로 3줄이 나왔어요. **`loc`은 끝(2)을 넣어요.** K2에서 자세히 봐요.

| 이름표 | 설비 | 형체력 | 등급 | `loc[0:2, ["설비", "등급"]]` |
|---|---|---|---|---|
| 0 | A | 250 | 양품 | 남음 (설비, 등급만) |
| 1 | B | 310 | 불량 | 남음 |
| 2 | A | 270 | 양품 | 남음 ← 끝 2도 들어가요 |
| 3 | C | 330 | 주의 | 안 남음 |

---

**하려는 일 ④:** 칸 **하나**, 그리고 열 **하나 전부**를 `loc`으로 꺼내고 싶어요.

**01 방식**

```python
print(rows[1][1])          # 1번 줄의 1번 칸

col = []
for row in rows:
    col.append(row[0])     # 줄마다 0번 칸(설비)
print(col)
```

결과:

```
310
['A', 'B', 'A', 'C']
```

**pandas 방식**

```python
print(df.loc[1, "형체력"])
print(df.loc[:, "설비"].tolist())
```

결과:

```
310
['A', 'B', 'A', 'C']
```

- `df.loc[1, "형체력"]` = 이름표 1인 줄, 형체력 열이 만나는 칸 하나.
- `:` 하나만 쓰면 "전부"예요. `df.loc[:, "설비"]` = 줄은 전부, 열은 설비. 04의 `df["설비"]`와 같은 열이에요.

**나란히 비교**

| 하려는 일 | 01 방식 (`rows`) | pandas `loc` | 나오는 것 |
|---|---|---|---|
| 줄 하나 | `rows[1]` | `df.loc[1]` | Series |
| 줄 여러 개 | `[rows[0], rows[2]]` | `df.loc[[0, 2]]` | DataFrame |
| 줄 구간 + 열 몇 개 | `for row in rows[0:3]:` + `[row[0], row[2]]` | `df.loc[0:2, ["설비", "등급"]]` | DataFrame (**3줄**) |
| 칸 하나 | `rows[1][1]` | `df.loc[1, "형체력"]` | 값 하나 |
| 열 하나 전부 | `for row in rows:` + `row[0]` | `df.loc[:, "설비"]` | Series |

> 💡 규칙 하나: **하나를 주면 Series(또는 값), 목록이나 구간을 주면 DataFrame**이에요.

실습 파일의 진짜 코드 (1번 섹션):

```python
one = small.loc[0]                                          # 1
picked = small.loc[[0, 2, 4]]                               # 1-1
print(small.loc[0:2, ["설비ID", "형체력", "품질등급"]].to_string())   # 1-2
box = small.loc[0:2, "설비ID":"주조압력"]                     # 1-3
print("    small.at[0, '형체력']  :", small.at[0, "형체력"])    # 1-4
```

- 1: `small.loc[0]`은 길이 8짜리 Series예요 (열이 8개라서).
- 1-1: `small.loc[[0, 2, 4]]` → `(3, 8)` DataFrame.
- 1-2: `small.loc[0:2]` 줄 수가 **3**이에요.
- 1-3: 열도 구간으로 줄 수 있어요. `"설비ID":"주조압력"` = 설비ID부터 주조압력까지(끝 포함) → `(3, 3)`.
- 1-4: `small.at[0, "형체력"]`은 `small.loc[0, "형체력"]`과 같은 258.0이에요. `at`은 **칸 하나만** 꺼내는 전용 도구예요. `loc`만 써도 돼요. 남의 코드에서 보이면 "칸 하나를 꺼내는구나"로 읽어요.

### K2. `iloc` - 자리 번호로 고르기, 그리고 끝이 다른 함정 (함정 ①)

**하려는 일 ①:** 위에서 **두 줄**만 보고 싶어요.

```python
import pandas as pd

rows = [
    ["A", 250, "양품"],
    ["B", 310, "불량"],
    ["A", 270, "양품"],
    ["C", 330, "주의"],
]
df = pd.DataFrame({
    "설비": ["A", "B", "A", "C"],
    "형체력": [250, 310, 270, 330],
    "등급": ["양품", "불량", "양품", "주의"],
})
```

**01 방식 - 리스트 자르기**

```python
print(rows[0:2])
```

결과:

```
[['A', 250, '양품'], ['B', 310, '불량']]
```

01·02에서 배운 자르기예요. 끝 2는 빼요.

**pandas 방식 - `df.iloc[0:2]`**

```python
print(df.iloc[0:2])
```

결과:

```
  설비  형체력  등급
0  A  250  양품
1  B  310  불량
```

`iloc`은 **자리 번호**(위에서 몇 번째, 0부터)로 골라요. 2줄이에요. 그런데 K1의 `loc`에 같은 `0:2`를 주면요?

```python
print(df.loc[0:2])
```

결과:

```
  설비  형체력  등급
0  A  250  양품
1  B  310  불량
2  A  270  양품
```

3줄이에요. 세 가지를 나란히 세어 봐요.

```python
print(len(rows[0:2]), len(df.iloc[0:2]), len(df.loc[0:2]))
```

결과:

```
2 2 3
```

**함정 ①이에요.**

| 쓴 것 | 읽는 법 | 고르는 줄 | 줄 수 |
|---|---|---|---|
| `rows[0:2]` | 0번째부터 2번째 **앞까지** (파이썬 자르기) | 0, 1 | 2 |
| `df.iloc[0:2]` | 0번째부터 2번째 **앞까지** | 0, 1 | 2 |
| `df.loc[0:2]` | 이름표 0**부터** 이름표 2**까지** | 0, 1, 2 | **3** |

- `iloc`은 파이썬 리스트 자르기와 규칙이 똑같아요. **`loc`만 끝을 넣어요.** pandas 공식 문서에도 "보통 파이썬 자르기와 달리 (`loc`은) 시작과 끝을 **둘 다** 넣는다"고 적혀 있어요 (더 알고 싶으면 - 참고 자료 1).
- 코드가 둘 다 `0:2`로 똑같이 생겨서 눈으로는 못 잡아요. **고른 다음 줄 수를 세요.**

---

**하려는 일 ②:** **맨 뒤 줄**을 꺼내고 싶어요.

**01 방식**

```python
print(rows[-1])
```

결과:

```
['C', 330, '주의']
```

**pandas 방식 - `iloc[-1]`**

```python
print(df.iloc[-1])
```

결과:

```
설비       C
형체력    330
등급      주의
Name: 3, dtype: object
```

`-1`은 리스트처럼 "뒤에서 첫 번째 자리"예요. 꺼낸 줄의 `Name: 3`을 보면 그 줄의 이름표는 3이에요. 자리(-1)와 이름표(3)가 다르다는 걸 기억해 둬요. 그런데 `loc`에 `-1`을 주면요?

```python
print(df.loc[-1])
```

결과 (오류 메시지의 마지막 줄):

```
KeyError: -1
```

`loc`은 이름표가 -1인 줄을 찾아요. 그런 이름표는 없어요. **"뒤에서 몇 번째" 같은 자리는 `iloc`으로만** 말해요.

---

**하려는 일 ③:** 칸 하나를 **번호로** 꺼내고 싶어요. 0번째 줄의 1번째 열이요.

**01 방식**

```python
print(rows[0][1])
```

결과:

```
250
```

**pandas 방식 - `iloc[줄 번호, 열 번호]`**

```python
print(df.iloc[0, 1])
print(df.columns[1])
```

결과:

```
250
형체력
```

1번째 열이 "형체력"이라는 건 `df.columns[1]`로 세어 봐야 알아요. 그래서 **열은 보통 `loc`으로 이름을 써요.**

---

**하려는 일 ④:** `loc`과 `iloc`을 섞어 쓰면 어떻게 되는지 알고 싶어요. 오류 이름이 원인을 알려 줘요.

먼저 01에서 본 오류 두 개를 떠올려요. 리스트는 번호가 넘치면, 딕셔너리는 없는 이름을 찾으면 멈춰요.

```python
print(rows[10])
```

결과 (오류 메시지의 마지막 줄):

```
IndexError: list index out of range
```

```python
team = {"A": "1반", "B": "2반"}
print(team["C"])
```

결과 (오류 메시지의 마지막 줄):

```
KeyError: 'C'
```

`iloc`은 리스트처럼, `loc`은 딕셔너리처럼 멈춰요.

```python
print(df.iloc[10])
```

결과 (오류 메시지의 마지막 줄):

```
IndexError: single positional indexer is out-of-bounds
```

```python
print(df.loc[0, 1])
```

결과 (오류 메시지의 마지막 줄):

```
KeyError: 1
```

```python
print(df.iloc[0, "형체력"])
```

결과 (오류 메시지의 마지막 줄):

```
ValueError: Location based indexing can only have [integer, integer slice (START point is INCLUDED, END point is EXCLUDED), listlike of integers, boolean array] types
```

| 쓴 것 | 오류 | 뜻 | 01에서 닮은 것 |
|---|---|---|---|
| `df.iloc[10]` | `IndexError` | 자리 번호가 범위를 넘었어요 (4줄뿐) | `rows[10]` → `IndexError` |
| `df.loc[0, 1]` | `KeyError: 1` | 이름이 1인 열이 없어요 | `team["C"]` → `KeyError` |
| `df.loc[-1]` | `KeyError: -1` | 이름표가 -1인 줄이 없어요 | `team["C"]` → `KeyError` |
| `df.iloc[0, "형체력"]` | `ValueError` | `iloc`에는 번호만 넣을 수 있어요 | - |

마지막 `ValueError` 메시지를 보면 `iloc`이 받는 것이 적혀 있어요. "정수, 정수 구간(**START point is INCLUDED, END point is EXCLUDED** = 시작은 넣고 끝은 뺀다), 정수 목록, True/False 배열". 함정 ①의 규칙이 오류 메시지 안에도 적혀 있는 거예요.

> 💡 짝으로 기억해요. **`KeyError`는 이름 문제(`loc`), `IndexError`는 번호 문제(`iloc`)** 예요.

**나란히 비교**

| | 01 리스트 `rows` | `df.iloc` | `df.loc` |
|---|---|---|---|
| 무엇으로 찾나 | 자리 번호 | 자리 번호 | 이름표 (열은 이름) |
| `[0:2]` | 2줄 | 2줄 | **3줄** |
| 맨 뒤 | `rows[-1]` | `df.iloc[-1]` | 안 돼요 (`KeyError`) |
| 칸 하나 | `rows[0][1]` | `df.iloc[0, 1]` | `df.loc[0, "형체력"]` |
| 없는 것을 찾으면 | `IndexError` | `IndexError` | `KeyError` |

실습 파일의 진짜 코드 (2번, 3번 섹션):

```python
print("    small.iloc[-1] 의 샷:", small.iloc[-1]["샷"])            # 2   -> 30
print(small.iloc[0:2, 1:4].to_string())                           # 2-1
print(small.iloc[[0, 2, 4], [1, 6]].to_string())                  # 2-1
print("    small.iloc[0, 6] :", small.iloc[0, 6], "/ small.iat[0, 6] :", small.iat[0, 6])  # 2-2
print("    small.iloc[:5] 와 small.head(5) 가 같나:", small.iloc[:5].equals(small.head(5)))  # 2-3
print("    loc[0:5]  :", len(small.loc[0:5]), "줄")                 # 3   -> 6 줄
print("    iloc[0:5] :", len(small.iloc[0:5]), "줄")                # 3   -> 5 줄
```

- `small.iloc[-1]["샷"]`은 두 단계예요. ① `small.iloc[-1]`로 맨 뒤 줄(Series)을 꺼내고 ② 그 Series에서 `["샷"]` 칸을 꺼내요. → 30.
- 2-1: `iloc[0:2, 1:4]` = 0·1번째 줄, 1·2·3번째 열(설비ID, 실린더압력, 주조압력). 열 구간도 끝(4)을 빼요. `iloc[[0, 2, 4], [1, 6]]` = 줄 세 개, 열 두 개(설비ID, 형체력).
- 2-2: `iat`은 `at`의 번호 버전이에요. 칸 하나 전용. 둘 다 258.0이에요.
- 2-3: `.equals(다른 표)`는 두 표가 모양도 값도 같으면 True예요. `iloc[:5]`와 `head(5)`는 같아요 (`True`).
- 3: 같은 `0:5`인데 6줄과 5줄. 샷으로 보면 `[1, 2, 3, 4, 5, 6]`과 `[1, 2, 3, 4, 5]`예요.
- 3-2: 오류 넷 - `iloc`에 열 이름 → `ValueError`, `loc`에 열 번호 → `KeyError : 2`, 없는 이름표 `loc[100]` → `KeyError : 100`, 범위 밖 `iloc[100]` → `IndexError`.

### K3. 조건으로 줄 고르기 - 참·거짓 목록(마스크)을 대괄호에

**하려는 일 ①:** 형체력이 300을 넘는 줄만 남기고 싶어요.

```python
import pandas as pd

rows = [
    ["A", 250, "양품"],
    ["B", 310, "불량"],
    ["A", 270, "양품"],
    ["C", 330, "주의"],
]
df = pd.DataFrame({
    "설비": ["A", "B", "A", "C"],
    "형체력": [250, 310, 270, 330],
    "등급": ["양품", "불량", "양품", "주의"],
})
```

**01 방식 - for + if로 줄을 통째로 담기 (01 K5)**

```python
picked = []
for row in rows:
    if row[1] > 300:          # 1번 칸(형체력)이 300을 넘으면
        picked.append(row)    # 그 줄을 통째로 담아요
print(picked)
# ↑ 위 코드를 한 줄로 줄이면 (남이 쓴 코드에서 자주 봐요):
# picked = [row for row in rows if row[1] > 300]
# [한 줄로 바꾸는 순서]
#   ① .append( ) 괄호 안에 있던 것을 맨 앞에   → row
#   ② for 줄을 콜론(:) 빼고 그 뒤에           → for row in rows
#   ③ if 줄을 콜론(:) 빼고 맨 뒤에            → if row[1] > 300
#   ④ 전체를 대괄호 [ ] 로 감싸요             → [row for row in rows if row[1] > 300]
#   빈 리스트를 만드는 줄(picked = [])과 .append( ) 는 [ ] 가 대신 해 줘요.
```

결과:

```
[['B', 310, '불량'], ['C', 330, '주의']]
```

| 바퀴 | `row` | `row[1] > 300` | 지금까지 `picked` |
|---|---|---|---|
| 1 | `['A', 250, '양품']` | False ❌ | `[]` |
| 2 | `['B', 310, '불량']` | True ⭕ | B 줄 |
| 3 | `['A', 270, '양품']` | False ❌ | B 줄 |
| 4 | `['C', 330, '주의']` | True ⭕ | B 줄, C 줄 |

**02·03 방식 - NumPy의 True/False 배열 (02 K6)**

```python
import numpy as np

force = np.array([250, 310, 270, 330])
big = force > 300
print(big)
print(force[big])
```

결과:

```
[False  True False  True]
[310 330]
```

NumPy는 ① 조건으로 True/False 배열을 만들고 ② 그 배열을 대괄호에 넣었어요. 그런데 남은 건 **형체력 숫자뿐**이에요. 설비와 등급까지 같이 남기려면 03 K5처럼 배열마다 `[big]`을 따로 붙여야 했어요.

**pandas 방식 1단계 - 조건을 걸면 True/False 목록이 나와요**

```python
mask = df["형체력"] > 300
print(mask)
```

결과:

```
0    False
1     True
2    False
3     True
Name: 형체력, dtype: bool
```

- NumPy의 `big`과 True/False가 똑같아요. 다른 점은 왼쪽에 **이름표**가 붙어 있다는 거예요. 줄마다 "이 줄은 300보다 크니?"의 답이에요.
- 아직 아무 줄도 고르지 않았어요. 이 True/False 목록을 **불리언 Series** 또는 **마스크(mask)** 라고 불러요.
- `Name: 형체력`은 어느 열로 만들었는지, `dtype: bool`은 True/False 종류라는 뜻이에요.

**pandas 방식 2단계 - 그 목록을 `loc`의 줄 자리에 넣어요**

```python
print(df.loc[mask])
```

결과:

```
  설비  형체력  등급
1  B  310  불량
3  C  330  주의
```

True인 줄이 **통째로** 남았어요. 설비·등급도 같이요.

| 이름표 | 설비 | 형체력 | `mask` | `df.loc[mask]`에 |
|---|---|---|---|---|
| 0 | A | 250 | False | 안 남음 |
| 1 | B | 310 | True | 남음 |
| 2 | A | 270 | False | 안 남음 |
| 3 | C | 330 | True | 남음 |

`loc` 없이 `df[mask]`로 써도 같은 표가 나와요. 실습 파일은 두 가지를 다 써요.

```python
print(df[mask].equals(df.loc[mask]))
```

결과:

```
True
```

> 💡 04에서 `df["열 이름"]`은 열을 골랐어요. 대괄호에 **글자**를 주면 열, **True/False 목록**을 주면 줄을 골라요. 헷갈리면 줄은 늘 `loc`으로 써요.

---

**하려는 일 ②:** 300을 넘은 줄의 **설비 이름만** 알고 싶어요. 판정은 형체력으로, 꺼내는 건 설비 열에서 해요.

**01 방식**

```python
names = []
for row in rows:
    if row[1] > 300:           # 판정은 1번 칸(형체력)
        names.append(row[0])   # 담는 건 0번 칸(설비)
print(names)
```

결과:

```
['B', 'C']
```

**pandas 방식 - `loc[마스크, 열]`**

```python
print(df.loc[mask, "설비"].tolist())
```

결과:

```
['B', 'C']
```

K1의 `loc[줄, 열]` 그대로예요. 줄 자리에 마스크, 열 자리에 열 이름. 03 K5의 `cycle[oil > 50]`(판정한 배열과 꺼내는 배열이 다름)과 같은 일을 표 하나 안에서 해요. **실습 파일이 가장 많이 쓰는 모양이에요.**

---

**하려는 일 ③:** 300을 넘은 줄이 **몇 줄**인지 세고 싶어요.

**01 방식**

```python
print(len(picked))
```

결과:

```
2
```

**pandas 방식 - `mask.sum()`**

```python
print(mask.sum())
```

결과:

```
2
```

02 K6과 같아요. True는 1, False는 0으로 더해져서 **True 개수 = 골라지는 줄 수**예요.

---

**하려는 일 ④:** 반대로, 300을 **넘지 않은** 줄을 고르고 싶어요.

**01 방식 - `not`**

```python
rest = []
for row in rows:
    if not row[1] > 300:
        rest.append(row)
print(rest)
```

결과:

```
[['A', 250, '양품'], ['A', 270, '양품']]
```

**pandas 방식 - `~` (물결표)**

```python
print((~mask).tolist())
print(df.loc[~mask])
```

결과:

```
[True, False, True, False]
  설비  형체력  등급
0  A  250  양품
2  A  270  양품
```

`~`는 True와 False를 뒤집어요. 03 K4의 `~np.isnan(x)`와 같아요. 배열·Series에는 `not` 대신 `~`를 써요.

---

**하려는 일 ⑤:** 형체력에 **빈 칸**이 섞여 있으면 조건이 어떻게 되는지 보고 싶어요. 로그 200줄 중 14줄이 그래요.

03 K4에서 본 것처럼 `nan`은 **어느 크기 비교에도 False**예요. pandas도 같아요.

```python
s = pd.Series([250, 310, None, 330])
print(s.tolist())
```

결과:

```
[250.0, 310.0, nan, 330.0]
```

`None`을 넣으면 빈 칸이 되고 `nan`으로 찍혀요. 그래서 열 전체가 소수(250.0)가 됐어요 (K7 함정 ⑥에서 다시 봐요).

```python
print((s > 300).tolist())
print((s <= 300).tolist())
print((s > 300).sum() + (s <= 300).sum())
```

결과:

```
[False, True, False, True]
[True, False, False, False]
3
```

"300 초과" 2개 + "300 이하" 1개 = 3개예요. 전체는 4개예요. 빈 칸 1개가 **양쪽에서 다 빠졌어요.**

빈 칸을 찾는 건 04 K5의 `isna()`예요 (03의 `np.isnan`과 같은 일).

```python
print(s.isna().tolist())
print(s.isna().sum())
```

결과:

```
[False, False, True, False]
1
```

그런데 `~`로 뒤집으면 빈 칸은 어디로 갈까요?

```python
print((~(s > 300)).tolist())
print((~(s > 300)).sum())
```

결과:

```
[True, False, True, False]
2
```

| 이름표 | `s` | `s > 300` | `s <= 300` | `~(s > 300)` | `s.isna()` |
|---|---|---|---|---|---|
| 0 | 250 | False | True | True | False |
| 1 | 310 | True | False | False | False |
| 2 | nan | **False** | **False** | **True** | True |
| 3 | 330 | True | False | False | False |
| 합 | | 2 | 1 | 2 | 1 |

- `s <= 300`은 빈 칸을 **빼고** 1개, `~(s > 300)`은 빈 칸을 **넣고** 2개예요. "300 이하"와 "300 초과가 아닌 것"은 같은 말 같지만 빈 칸이 있으면 숫자가 달라요.
- 그래서 **조건으로 나눠 센 숫자를 더해 전체가 안 되면 먼저 빈 칸을 의심해요.** `isna()` 1 + `notna()` 3 = 4처럼 "비었나 / 안 비었나"는 합이 정확히 맞아요.

**나란히 비교**

| 하려는 일 | 01 방식 | 02·03 NumPy | pandas |
|---|---|---|---|
| 조건 판정 | `if row[1] > 300:` (한 줄씩) | `force > 300` | `df["형체력"] > 300` (줄마다, 이름표 붙음) |
| 줄 고르기 | `picked.append(row)` | `force[big]` (값만) | `df.loc[mask]` (줄 통째로) |
| 다른 열 꺼내기 | `names.append(row[0])` | `cycle[big]` | `df.loc[mask, "설비"]` |
| 개수 | `len(picked)` | `big.sum()` | `mask.sum()` |
| 반대 | `not` | `~big` | `~mask` |
| 빈 칸 찾기 | - | `np.isnan(x)` | `s.isna()` |

실습 파일의 진짜 코드 (5번, 6번 섹션):

```python
mask = shot["형체력"] > 300                                     # 5   True 80 / False 120
print("    형체력 <= 300 :", int((shot["형체력"] <= 300).sum()), "줄")   # 5-1 106
print("    isna()  True 개수:", int(shot["형체력"].isna().sum()))       # 5-2 14
heavy = shot[mask]                                             # 6   (80, 8)
print("    shot.loc[mask, '형체력'] 평균: %.2f" % shot.loc[mask, "형체력"].mean())  # 6-1 367.57
rest = shot.loc[~mask]                                         # 6-2 (120, 8)
part2 = shot.loc[mask].copy()                                  # 6-3
```

- 5-1: `> 300`은 80줄, `<= 300`은 106줄, 더하면 186줄이에요. 로그는 200줄이에요. 빠진 14줄이 형체력 빈 칸이에요. 위의 작은 예시와 같은 일이 200줄에서 일어나요.
- `int(...)`로 감싼 건 화면에 깔끔한 정수로 찍으려고예요.
- 6-1: 줄 거르기와 열 고르기를 한 번에 하고 `.mean()`까지 붙였어요. 안쪽부터 읽으면 ① `shot.loc[mask, "형체력"]` 300 넘는 줄의 형체력 열 ② `.mean()` 그 평균 → 367.57.
- 6-2: `~mask`는 **120줄**이라 80 + 120 = 200이 맞아요. 5-1의 `<= 300`(106줄)과 달라요. 빈 칸 14줄이 `~` 쪽에 들어갔어요. 숫자를 보고할 때는 어느 쪽으로 셌는지 밝혀요.
- 6-3: 거른 표를 고쳐도 **원본은 그대로**예요. 거른 표에 새 열을 더할 거면 `.copy()`를 붙여서 "따로 쓰는 표"라는 걸 코드에 드러내요 (더 알고 싶으면 - pandas 3).

### K4. 조건 두 개 엮기 - `&` `|` `~`, 그리고 `isin` · `between` (함정 ③)

**하려는 일 ①:** 형체력이 260을 넘고, **그리고** 양품인 줄을 고르고 싶어요.

```python
import pandas as pd

rows = [
    ["A", 250, "양품"],
    ["B", 310, "불량"],
    ["A", 270, "양품"],
    ["C", 330, "주의"],
]
df = pd.DataFrame({
    "설비": ["A", "B", "A", "C"],
    "형체력": [250, 310, 270, 330],
    "등급": ["양품", "불량", "양품", "주의"],
})
```

**01 방식 - `if ... and ...`**

```python
both_list = []
for row in rows:
    if row[1] > 260 and row[2] == "양품":
        both_list.append(row)
print(both_list)
```

결과:

```
[['A', 270, '양품']]
```

**pandas 방식 - 조건 두 개를 따로 만들고 `&`로 엮기**

```python
big = df["형체력"] > 260
good = df["등급"] == "양품"
print(big.tolist())
print(good.tolist())
```

결과:

```
[False, True, True, True]
[True, False, True, False]
```

```python
print((big & good).tolist())
print(df.loc[big & good])
```

결과:

```
[False, False, True, False]
  설비  형체력  등급
2  A  270  양품
```

`&`는 줄마다 짝지어서 "둘 다 True면 True"예요. 03 K5의 `(oil > 50) & (power > 59)`와 같아요. 하나라도면 `|`, 뒤집기는 `~`예요.

```python
print((big | good).tolist())
print((~good).tolist())
```

결과:

```
[True, True, True, True]
[False, True, False, True]
```

| 이름표 | 형체력 | 등급 | `big` | `good` | `big & good` | `big \| good` | `~good` |
|---|---|---|---|---|---|---|---|
| 0 | 250 | 양품 | F | T | F | T | F |
| 1 | 310 | 불량 | T | F | F | T | T |
| 2 | 270 | 양품 | T | T | **T** | T | F |
| 3 | 330 | 주의 | T | F | F | T | T |

| 01 방식 (값 하나) | pandas (줄마다) | 뜻 |
|---|---|---|
| `and` | `&` | 둘 다 True |
| `or` | `\|` | 하나라도 True |
| `not` | `~` | 뒤집기 |

변수에 안 담고 한 줄로 쓰면 이래요. **조건마다 괄호**를 씌운 걸 보세요.

```python
print(df.loc[(df["형체력"] > 260) & (df["등급"] == "양품")])
```

결과:

```
  설비  형체력  등급
2  A  270  양품
```

---

**함정 ③이에요 - `and`를 쓰거나 괄호를 빼면 오류가 나요.** 이 단원 함정 중 오류가 나는 건 이것 하나뿐이에요.

```python
print(df.loc[(df["형체력"] > 260) and (df["등급"] == "양품")])
```

결과 (오류 메시지의 마지막 줄):

```
ValueError: The truth value of a Series is ambiguous. Use a.empty, a.item(), a.any() or a.all().
```

"Series의 참·거짓이 애매하다(ambiguous)"는 뜻이에요. `and`는 양쪽에서 True/False를 **하나씩** 받아야 하는데, True/False가 4개 든 Series를 받아서 하나로 답할 수 없어요. 03 K5에서 배열에 `not`을 썼을 때와 같은 오류예요.

```python
print(df.loc[df["형체력"] > 260 & df["등급"] == "양품"])
```

결과 (오류 메시지의 마지막 줄):

```
TypeError: unsupported operand type(s) for &: 'int' and 'StringArray'
```

`&`는 썼는데 괄호를 뺐어요. 파이썬은 `&`를 `>`·`==`보다 **먼저** 계산해요. 그래서 이렇게 읽어요.

| 내가 쓴 것 | 파이썬이 읽는 순서 |
|---|---|
| `df["형체력"] > 260 & df["등급"] == "양품"` | `df["형체력"] > (260 & df["등급"]) == "양품"` |

`260 & df["등급"]`(숫자 & 글자 목록)부터 하려다 "int와 StringArray(글자 목록)는 &를 못 한다"고 멈췄어요. pandas 공식 문서도 같은 예를 들며 괄호를 쓰라고 해요 (참고 자료 1). 메시지는 열 종류에 따라 달라요. 실습 파일 7번처럼 숫자 열끼리면 `Cannot perform 'rand_' ...`로 나와요. **메시지에 `rand_`나 `unsupported operand type(s) for &`가 보이면 괄호를 빠뜨린 거예요.**

고치는 법은 둘 다 같아요. **`(조건1) & (조건2)`**.

---

**하려는 일 ②:** 등급이 "불량" **또는** "주의"인 줄을 고르고 싶어요.

**01 방식 - `in` (리스트 안에 있니?)**

```python
warn_list = []
for row in rows:
    if row[2] in ["불량", "주의"]:
        warn_list.append(row[0])
print(warn_list)
```

결과:

```
['B', 'C']
```

**pandas 방식 - `isin([...])`**

```python
warn = df["등급"].isin(["불량", "주의"])
print(warn.tolist())
print(df.loc[warn, "설비"].tolist())
```

결과:

```
[False, True, False, True]
['B', 'C']
```

`|` 두 개로 써도 같아요.

```python
same = (df["등급"] == "불량") | (df["등급"] == "주의")
print(same.equals(warn))
```

결과:

```
True
```

01의 `값 in [목록]`이 pandas에서는 `열.isin([목록])`이에요. 값이 많을수록 `|`로 잇는 것보다 훨씬 짧아요.

---

**하려는 일 ③:** 형체력이 260 이상 310 이하인 줄을 고르고 싶어요.

**01 방식 - 비교를 이어 쓰기**

```python
mid_list = []
for row in rows:
    if 260 <= row[1] <= 310:
        mid_list.append(row[1])
print(mid_list)
```

결과:

```
[310, 270]
```

**pandas 방식 - `between(a, b)`**

```python
mid = df["형체력"].between(260, 310)
print(mid.tolist())
print(mid.equals((df["형체력"] >= 260) & (df["형체력"] <= 310)))
```

결과:

```
[False, True, True, False]
True
```

`between(260, 310)`은 **양쪽 끝을 넣어요** (310도 True). `(x >= 260) & (x <= 310)`과 같아요. 끝을 빼려면 `inclusive="neither"`를 줘요 (실습 파일 8번).

**나란히 비교**

| 하려는 일 | 01 방식 | pandas |
|---|---|---|
| 둘 다 | `if a > 260 and b == "양품":` | `(df["형체력"] > 260) & (df["등급"] == "양품")` |
| 하나라도 | `or` | `\|` |
| 목록 안에 있니 | `if row[2] in ["불량", "주의"]:` | `df["등급"].isin(["불량", "주의"])` |
| 사이에 있니 | `if 260 <= row[1] <= 310:` | `df["형체력"].between(260, 310)` |

실습 파일의 진짜 코드 (7번, 8번 섹션):

```python
both = (shot["형체력"] > 350) & (shot["사이클타임"] > 30)       # 7   77 줄
print("    섞어서 - 느린데 안 무거운 줄:", int((slow & ~heavy_mask).sum()), "줄")   # 7-1  7 줄
mid = shot["사이클타임"].between(20, 21)                        # 8   70 줄
pick3 = shot["품질등급"].isin(["불량", "주의"])                  # 8-1 38 줄
print(int((~shot["설비ID"].isin(master["설비ID"])).sum()))      # 8-1 15 줄
```

- 7-1의 검산 규칙: `&` 결과는 두 조건 중 **작은 쪽보다 클 수 없고**, `|` 결과는 **큰 쪽보다 작을 수 없어요.** 형체력 > 350이 77줄, 사이클타임 > 30이 84줄이라 `&` 77 ≤ 77, `|` 84 ≥ 84로 맞아요.
- `slow & ~heavy_mask` = 느리고, 그리고 무겁지 **않은** 줄 → 7줄. `&`와 `~`를 섞을 수 있어요.
- 8-1의 마지막 줄은 안쪽부터 읽어요. ① `master["설비ID"]` 대장의 설비 다섯 개 ② `shot["설비ID"].isin(...)` 로그 줄마다 "대장에 있니?" ③ `~` 뒤집어서 "대장에 없니?" ④ `.sum()` 그런 줄 수 → **15줄**(DIE-C-01). 14번 섹션에서 merge로 센 숫자와 맞춰 봐요.
- 8-2의 `.str.startswith("DIE-A")`, `.str.contains("B-")`는 글자 조건이에요. 이름만 알아 둬요 (더 알고 싶으면).
- 9번 `query`는 조건을 따옴표 안에 글자로 적는 다른 방법이에요 (더 알고 싶으면).

### K5. 거른 표의 이름표 - `iloc`으로 세기, `reset_index` · `set_index` (함정 ②)

**하려는 일 ①:** 양품만 거른 뒤, 그 표의 **두 번째 줄** 형체력을 알고 싶어요.

```python
import pandas as pd

rows = [
    ["A", 250, "양품"],
    ["B", 310, "불량"],
    ["A", 270, "양품"],
    ["C", 330, "주의"],
]
df = pd.DataFrame({
    "설비": ["A", "B", "A", "C"],
    "형체력": [250, 310, 270, 330],
    "등급": ["양품", "불량", "양품", "주의"],
})
```

**01 방식 - 거른 리스트는 번호가 0부터 다시 매겨져요**

```python
good_list = []
for row in rows:
    if row[2] == "양품":
        good_list.append(row)
print(good_list)
print(good_list[1])
```

결과:

```
[['A', 250, '양품'], ['A', 270, '양품']]
['A', 270, '양품']
```

새 리스트에 담았으니 자리 번호는 0, 1이에요. `good_list[1]`은 두 번째 줄(270)이에요.

**pandas 방식 - 거른 표에는 원래 이름표가 따라와요**

```python
good_rows = df.loc[df["등급"] == "양품"]
print(good_rows)
print(good_rows.index.tolist())
```

결과:

```
  설비  형체력  등급
0  A  250  양품
2  A  270  양품
[0, 2]
```

이름표가 `[0, 1]`이 아니라 `[0, 2]`예요. 거른 표에도 원래 표의 이름표가 그대로 붙어 있어요. 그래서 원래 표의 몇 번 줄이었는지 알 수 있어요. 대신 **"몇 번째 줄"과 "이름표"가 달라져요.**

```python
print(good_rows.iloc[1]["형체력"])
```

결과:

```
270
```

```python
print(good_rows.loc[2, "형체력"])
```

결과:

```
270
```

```python
print(good_rows.loc[1, "형체력"])
```

결과 (오류 메시지의 마지막 줄):

```
KeyError: 1
```

**함정 ②예요.**

| 쓴 것 | 찾는 방법 | 결과 |
|---|---|---|
| `good_list[1]` (01) | 새 리스트의 1번 자리 | 270 |
| `good_rows.iloc[1]` | 거른 표의 1번 자리 (위에서 두 번째) | 270 ⭕ |
| `good_rows.loc[2, ...]` | 이름표가 2인 줄 | 270 ⭕ (같은 줄) |
| `good_rows.loc[1, ...]` | 이름표가 1인 줄 | 없어요 → `KeyError: 1` |

01의 `리스트[번호]`와 같은 건 `iloc`이에요. **거른 표에서 "몇 번째 줄"은 언제나 `iloc`으로 말해요.**

---

`KeyError`가 나면 차라리 다행이에요. **오류 없이 엉뚱한 줄이 나오는 경우**가 더 무서워요. 형체력 260 넘는 줄만 걸러 봐요.

```python
heavy = df.loc[df["형체력"] > 260]
print(heavy)
```

결과:

```
  설비  형체력  등급
1  B  310  불량
2  A  270  양품
3  C  330  주의
```

이름표가 `1, 2, 3`이에요. "두 번째 줄"을 원해서 `iloc[1]`과 `loc[1]`을 써 보면요.

```python
print(heavy.iloc[1]["형체력"])
print(heavy.loc[1, "형체력"])
```

결과:

```
270
310
```

`iloc[1]`은 두 번째 줄(270)이에요. `loc[1]`은 이름표 1인 줄, 즉 **첫 번째 줄(310)** 이에요. 이름표 1이 그 표에 있어서 **오류 없이** 다른 값이 나왔어요. 실습 파일 4-2번이 이 장면이에요.

---

**하려는 일 ②:** 거른 표의 이름표를 01 리스트처럼 0, 1, 2...로 다시 매기고 싶어요.

**pandas 방식 - `reset_index(drop=True)`**

```python
renum = good_rows.reset_index(drop=True)
print(renum)
print(renum.loc[1, "형체력"])
```

결과:

```
  설비  형체력  등급
0  A  250  양품
1  A  270  양품
270
```

이제 이름표와 자리 번호가 같아서 `loc[1]`도 두 번째 줄이에요. `drop=True`는 "옛 이름표는 버려"예요. 빼면 옛 이름표가 `index`라는 열로 남아요.

```python
print(good_rows.reset_index())
```

결과:

```
   index 설비  형체력  등급
0      0  A  250  양품
1      2  A  270  양품
```

---

**하려는 일 ③:** 반대로, **설비 이름을 이름표로** 올려서 `loc["A"]`처럼 이름으로 부르고 싶어요. 설비 A의 형체력 평균을 내려고요.

**01 방식 - for + if로 A만 모아 평균**

```python
a_list = []
for row in rows:
    if row[0] == "A":
        a_list.append(row[1])
print(a_list)
print(sum(a_list) / len(a_list))
```

결과:

```
[250, 270]
260.0
```

**pandas 방식 - `set_index("열")`**

```python
byid = df.set_index("설비")
print(byid)
```

결과:

```
    형체력  등급
설비         
A   250  양품
B   310  불량
A   270  양품
C   330  주의
```

설비 열이 왼쪽 이름표 자리로 올라갔어요. 열은 2개(형체력, 등급)로 줄었어요.

```python
print(byid.loc["A"])
print(byid.loc["A", "형체력"].mean())
```

결과:

```
    형체력  등급
설비         
A   250  양품
A   270  양품
260.0
```

- 이름표는 **겹쳐도 돼요.** 그러면 `loc`이 그 이름표의 줄을 **전부** 줘요 (A가 2줄).
- `byid.loc["A", "형체력"]`은 A 줄들의 형체력 열이고, `.mean()`으로 평균 260.0이에요. 01 방식의 for + if + 평균이 한 줄이 됐어요.
- 설비 **하나씩** 이렇게 평균을 내는 일을 06에서 `groupby`로 설비 **전부 한 번에** 해요.

**나란히 비교**

| 하려는 일 | 01 방식 | pandas |
|---|---|---|
| 거른 결과의 두 번째 줄 | `good_list[1]` (번호가 다시 매겨짐) | `good_rows.iloc[1]` (이름표는 그대로) |
| 번호 다시 매기기 | (필요 없음) | `good_rows.reset_index(drop=True)` |
| 설비 A의 형체력 평균 | for + `if row[0] == "A"` + `sum / len` | `df.set_index("설비").loc["A", "형체력"].mean()` |

실습 파일의 진짜 코드 (4번 섹션, 실습 ①):

```python
bad = small[small["품질등급"] == "불량"]                     # 4   이름표 [4, 9, 14, 19, 24, 29]
print("    bad.iloc[0] 의 샷:", bad.iloc[0]["샷"])            # 4-1 5
front = small.iloc[0:10]                                      # 4-2
chosen = front[front["품질등급"] == "불량"]                    # 4-2 이름표 [4, 9]
print("    reset_index(drop=True) 뒤 이름표:", bad.reset_index(drop=True).index.tolist())  # 4-3
byid = small.set_index("설비ID")                               # 4-4
answer = small.loc[10:14, ["설비ID", "형체력", "품질등급"]]      # 실습 ① ①
same = small.iloc[10:15, [1, 6, 7]]                           # 실습 ① ②
```

- 4·4-1: 불량 6줄의 이름표가 `[4, 9, 14, 19, 24, 29]`라서 `bad.loc[0]`은 `KeyError : 0`이에요. 첫 줄은 `bad.iloc[0]`(샷 5)이고, 같은 줄을 `bad.loc[4]`로도 꺼낼 수 있어요.
- 4-2: 앞 10줄에서 불량만 거르면 2줄, 이름표 `[4, 9]`예요. 이 표에 이름표 4가 있어서 `loc[4]`가 **오류 없이** 첫 줄을 줘요. "다섯 번째 줄"을 바라고 `loc[4]`를 썼다면 엉뚱한 줄을 받고도 몰라요. **거른 표에서 위치는 `iloc`, `loc`에는 그 표에 실제로 있는 이름표만** 넣어요.
- 4-3: `reset_index(drop=True)` 뒤 이름표 `[0, 1, 2, 3, 4, 5]`. `drop=True`를 빼면 열이 `['index', '샷', '설비ID', ...]`로 하나 늘어요.
- 4-4: `set_index("설비ID")` 뒤 `(30, 7)`. `byid.loc["DIE-A-01"]`은 5줄, 형체력 평균 255.20.
- 실습 ①: 같은 5줄을 `loc[10:14]`와 `iloc[10:15]`로 골라 `.equals`가 True. 끝 숫자가 14와 15로 달라요(함정 ①). 열 번호 `[1, 6, 7]`은 설비ID·형체력·품질등급이에요.

### K6. `sort_values` - 줄 세우기 (함정 ④)

**하려는 일 ①:** 형체력이 큰 줄부터 표 전체를 세우고 싶어요. 04의 `describe()`는 최댓값이 384라는 건 알려 줘도 **그게 어느 샷인지**는 안 알려 줘요. 줄을 세우면 보여요.

```python
import pandas as pd

rows = [
    ["A", 250, "양품"],
    ["B", 310, "불량"],
    ["A", 270, "양품"],
    ["C", 330, "주의"],
]
df = pd.DataFrame({
    "설비": ["A", "B", "A", "C"],
    "형체력": [250, 310, 270, 330],
    "등급": ["양품", "불량", "양품", "주의"],
})
```

**01 방식 ① - 값만 세우면 어느 줄이었는지 사라져요**

```python
force_list = []
for row in rows:
    force_list.append(row[1])
print(sorted(force_list, reverse=True))
```

결과:

```
[330, 310, 270, 250]
```

`sorted(목록, reverse=True)`는 큰 것부터 세운 **새 목록**을 줘요 (01 실습 파일에 나온 모양). 값은 섰는데, 330이 어느 설비 줄이었는지는 알 수 없어요.

**01 방식 ② - 줄 통째로 세우려면 "무엇으로 비교할지"를 알려 줘야 해요**

```python
print(sorted(rows, key=lambda row: row[1], reverse=True))
```

결과:

```
[['C', 330, '주의'], ['B', 310, '불량'], ['A', 270, '양품'], ['A', 250, '양품']]
```

| 조각 | 뜻 |
|---|---|
| `sorted(rows, ...)` | 줄(작은 리스트)들을 세운 새 목록을 만들어요. `rows`는 그대로예요 |
| `key=lambda row: row[1]` | 줄마다 **1번 칸(형체력)** 을 꺼내서 그 값으로 비교해요. `lambda row: row[1]`은 "row를 받아 row[1]을 돌려주는 이름 없는 한 줄 함수"예요. 01 실습 파일 0번의 `sorted(pairs, key=lambda t: -t[1])`과 같은 모양이에요 |
| `reverse=True` | 큰 것부터 |

**pandas 방식 - `sort_values("열", ascending=False)`**

```python
rank = df.sort_values("형체력", ascending=False)
print(rank)
```

결과:

```
  설비  형체력  등급
3  C  330  주의
1  B  310  불량
2  A  270  양품
0  A  250  양품
```

| 01 방식 | pandas |
|---|---|
| `sorted(rows, ...)` | `df.sort_values(...)` |
| `key=lambda row: row[1]` (칸 번호) | `"형체력"` (열 이름) |
| `reverse=True` (큰 것부터) | `ascending=False` (작은 것부터가 아니게) |
| 새 목록을 줘요. `rows`는 그대로 | 새 표를 줘요. `df`는 그대로 |

- `ascending=True`(안 적으면 이것)는 작은 것부터예요.
- **줄 전체가** 움직였어요. 설비·등급도, 왼쪽 이름표도 같이 따라가서 이름표가 `3, 1, 2, 0`이에요.
- 원래 `df`는 그대로예요. 그래서 `rank = df.sort_values(...)`처럼 변수에 담아 써요.

```python
print(df["형체력"].tolist())
print(rank.index.tolist())
print(rank.iloc[0]["설비"])
```

결과:

```
[250, 310, 270, 330]
[3, 1, 2, 0]
C
```

세운 표의 맨 위 줄은 `iloc[0]`으로 꺼내요. 이름표가 뒤섞였으니 `loc[0]`은 맨 위가 아니에요 (K5).

---

**하려는 일 ②:** 형체력에 **빈 칸**이 있을 때 "제일 큰 값"을 찾고 싶어요.

```python
t = pd.DataFrame({"샷": [1, 2, 3, 4], "형체력": [270, None, 330, 250]})
up = t.sort_values("형체력")
print(up)
```

결과:

```
   샷    형체력
3  4  250.0
0  1  270.0
2  3  330.0
1  2    NaN
```

작은 것부터 세웠어요. 빈 칸(`NaN`)은 맨 뒤예요. 큰 것부터 세우면요?

```python
print(t.sort_values("형체력", ascending=False))
```

결과:

```
   샷    형체력
2  3  330.0
0  1  270.0
3  4  250.0
1  2    NaN
```

**함정 ④예요. 빈 칸은 작은 순이든 큰 순이든 맨 뒤로 가요.** 그래서 "작은 순으로 세운 뒤 맨 뒤 = 제일 큰 값"이라고 생각하면 틀려요.

```python
print(up["형체력"].tail(1).tolist())
print(t["형체력"].max())
```

결과:

```
[nan]
330.0
```

`tail(1)`(맨 뒤 1줄, 04)은 빈 칸이에요. 진짜 최댓값은 330이에요. **"제일 큰 것"은 `max()`나 `nlargest()`로 물어요.**

```python
print(t.nlargest(2, "형체력"))
```

결과:

```
   샷    형체력
2  3  330.0
0  1  270.0
```

`nlargest(N, "열")`은 큰 것 N개를 바로 뽑아요. 빈 칸은 알아서 빼요. 작은 것 N개는 `nsmallest`예요.

---

**하려는 일 ③:** 같은 값끼리는 어떤 순서로 설까요? 결과를 파일로 남길 거라 **돌릴 때마다 같은 순서**가 나와야 해요.

**01 방식 - `sorted`는 같은 값끼리 원래 순서를 지켜요**

```python
g_rows = [[1, "양품"], [2, "불량"], [3, "양품"], [4, "불량"], [5, "주의"]]
print(sorted(g_rows, key=lambda row: row[1]))
```

결과:

```
[[2, '불량'], [4, '불량'], [1, '양품'], [3, '양품'], [5, '주의']]
```

불량끼리는 샷 2 → 4, 양품끼리는 1 → 3으로 원래 순서 그대로예요. 파이썬 공식 문서에 "정렬은 안정적(stable)이라고 보장된다. 같은 키를 가진 것들은 원래 순서가 지켜진다"고 적혀 있어요 (참고 자료 5). 글자의 작은 순은 가나다순이에요 (불량 · 양품 · 주의).

**pandas 방식 - 기본 정렬은 그 약속을 안 해요**

pandas `sort_values`의 기본 방식(`quicksort`)은 같은 값끼리의 순서를 지킨다고 약속하지 않아요. 작은 표에서는 차이가 잘 안 보여서, 실습 파일과 같은 200줄 로그로 봐요.

```python
import os

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
shot = pd.read_csv(os.path.join(DATA, "13_diecasting_shot.csv"), encoding="utf-8-sig")

tie = shot.sort_values("품질등급")
print(tie["샷"].head(6).tolist())
```

결과 (`데이터분석` 또는 `데이터분석_실습` 폴더 안의 파일로 실행했을 때):

```
[200, 199, 181, 183, 184, 185]
```

```python
tie_stable = shot.sort_values("품질등급", kind="stable")
print(tie_stable["샷"].head(6).tolist())
```

결과:

```
[181, 182, 183, 184, 185, 186]
```

- 둘 다 맨 앞은 "불량" 20줄이에요. 기본 정렬은 그 안의 샷 순서가 뒤섞였고, `kind="stable"`은 181, 182, 183...으로 원래 순서예요.
- `kind="stable"`을 주면 pandas도 01의 `sorted`처럼 같은 값끼리 원래 순서를 지켜요. **결과를 남길 정렬에는 `kind="stable"`을 붙여요.** 07·08단원도 그렇게 써요.

---

**하려는 일 ④:** 등급 가나다순으로 세우고, **같은 등급 안에서는** 형체력 큰 순으로 세우고 싶어요.

```python
two = df.sort_values(["등급", "형체력"], ascending=[True, False])
print(two)
```

결과:

```
  설비  형체력  등급
1  B  310  불량
2  A  270  양품
0  A  250  양품
3  C  330  주의
```

- 열 이름을 **목록**으로 주면 앞 열이 1차 기준, 뒤 열이 2차 기준이에요.
- `ascending`도 열마다 하나씩 목록으로 줘요. 등급은 작은 순(True), 형체력은 큰 순(False). 그래서 양품 두 줄 중 270이 250보다 위예요.

**나란히 비교**

| 하려는 일 | 01 방식 | pandas |
|---|---|---|
| 큰 순으로 줄 세우기 | `sorted(rows, key=lambda row: row[1], reverse=True)` | `df.sort_values("형체력", ascending=False)` |
| 같은 값끼리 순서 지키기 | (`sorted`는 늘 지켜요) | `kind="stable"` |
| 빈 칸 | - | 늘 맨 뒤 (`na_position="first"`면 맨 앞) |
| 제일 큰 것 N개 | `sorted(force_list, reverse=True)[:N]` (값만) | `df.nlargest(N, "형체력")` (빈 칸 빼고) |
| 두 기준 | - | `sort_values(["등급", "형체력"], ascending=[True, False])` |

실습 파일의 진짜 코드 (10~12번 섹션, 실습 ②):

```python
rank = shot.sort_values("형체력", ascending=False)                     # 10
two = shot.sort_values(["품질등급", "형체력"], ascending=[True, False])  # 10-3
up = shot.sort_values("형체력")                                         # 11
tie_stable = shot.sort_values("품질등급", kind="stable")                # 11-2
top5 = shot.nlargest(5, "형체력")                                       # 12-1
ranked = report.sort_values("비스킷두께", ascending=False, kind="stable") # 실습 ②
```

- 10: 형체력 큰 순 맨 위는 샷 172(384.0, DIE-A-01)예요. 이름표 앞 5개는 `[171, 169, 166, 179, 168]`로 뒤섞여요.
- 10-2: Series(열 하나)를 정렬할 때는 열 이름을 안 줘요. `shot["설비ID"].value_counts().sort_values()`처럼요.
- 11: 작은 순 정렬의 뒤 3줄이 `[nan, nan, nan]`이에요. `tail(1)`은 `[nan]`, `max()`는 384.0이에요.
- 12: `sort_index()`는 이름표 순서로 되돌려요.
- 12-1: `nlargest(5)`의 샷 `[172, 163, 167, 169, 170]`과 `sort_values(...).head(5)`의 샷이 **달라요**(`False`). 형체력 382가 다섯 줄이라 둘째부터 다섯째 자리를 동점끼리 나눠 갖는데, 두 방법이 동점을 고르는 순서가 달라서예요.
- 12-2: 그래서 `nlargest`에는 `keep=`이 있어요. `keep="all"`이면 경계의 동점을 다 넣어서 5줄이 아니라 **6줄**이에요.

### K7. `merge` - 키로 짝지어 두 표를 옆으로 붙이기 (함정 ⑤~⑧)

**하려는 일 ①:** 로그의 줄마다, 대장에 적힌 그 설비의 **담당반**을 옆에 붙이고 싶어요. 형체력은 로그에, 정격형체력은 대장에 있어서 붙여야 "정격을 넘었나?"를 계산할 수 있어요.

작은 로그와 작은 대장을 **일부러 어긋나게** 만들어요. 로그에는 C가 있는데 대장에 없고, 대장에는 D가 있는데 로그에 없어요 (진짜 데이터와 같은 모양).

| 로그 (샷, 설비) | | 대장 (설비, 담당, 연도) | | |
|---|---|---|---|---|
| 1 | A | A | 1반 | 2018 |
| 2 | B | B | 2반 | 2020 |
| 3 | A | D | 3반 | 2024 |
| 4 | C | | | |

**01 방식 - 대장을 딕셔너리로 만들고, 줄마다 찾아 붙이기 (01 K6의 `.get`)**

```python
log_rows = [[1, "A"], [2, "B"], [3, "A"], [4, "C"]]      # [샷, 설비]
team = {"A": "1반", "B": "2반", "D": "3반"}               # 설비 -> 담당

joined_list = []
for row in log_rows:
    found = team.get(row[1])            # 대장에서 그 설비의 담당을 찾아요. 없으면 None
    joined_list.append(row + [found])   # 원래 줄 뒤에 붙여요
print(joined_list)
```

결과:

```
[[1, 'A', '1반'], [2, 'B', '2반'], [3, 'A', '1반'], [4, 'C', None]]
```

| 바퀴 | `row` | `team.get(row[1])` | 담은 줄 |
|---|---|---|---|
| 1 | `[1, 'A']` | `'1반'` | `[1, 'A', '1반']` |
| 2 | `[2, 'B']` | `'2반'` | `[2, 'B', '2반']` |
| 3 | `[3, 'A']` | `'1반'` | `[3, 'A', '1반']` ← A 정보가 또 쓰였어요 |
| 4 | `[4, 'C']` | `None` | `[4, 'C', None]` ← 대장에 없어요 |

**pandas 방식 - `pd.merge(왼쪽, 오른쪽, on="키", how="left")`**

```python
import pandas as pd

log = pd.DataFrame({"샷": [1, 2, 3, 4], "설비": ["A", "B", "A", "C"]})
master = pd.DataFrame({"설비": ["A", "B", "D"], "담당": ["1반", "2반", "3반"], "연도": [2018, 2020, 2024]})
print(pd.merge(log, master, on="설비", how="left"))
```

결과:

```
   샷 설비   담당      연도
0  1  A   1반  2018.0
1  2  B   2반  2020.0
2  3  A   1반  2018.0
3  4  C  NaN     NaN
```

| 01 방식 | `pd.merge`에서 | 뜻 |
|---|---|---|
| `for row in log_rows:` | 왼쪽 표 `log` | 왼쪽 표의 줄마다 |
| `team.get(row[1])` | `on="설비"` | 설비 열로 대장에서 짝을 찾아요. 키 열은 결과에 한 번만 남아요 |
| `row + [found]` | (오른쪽 열이 옆에 붙어요) | 담당·연도 두 열이 한 번에 붙어요 |
| `None` | `NaN` | 짝이 없으면 빈 칸 |
| 짝이 없어도 줄을 남김 | `how="left"` | 왼쪽 표의 줄은 전부 남겨요 |

- 대장의 A 정보가 로그의 A 줄 **두 군데 모두에** 복사됐어요.
- 이렇게 키로 짝지어 옆으로 붙이는 걸 merge(합치기)라고 해요.

---

**하려는 일 ②:** 대장에 없는 설비 줄은 **버리고** 싶어요.

**01 방식 - 대장에 있을 때만 담기**

```python
inner_list = []
for row in log_rows:
    if row[1] in team:                         # 대장에 그 설비가 있으면
        inner_list.append(row + [team[row[1]]])
print(inner_list)
```

결과:

```
[[1, 'A', '1반'], [2, 'B', '2반'], [3, 'A', '1반']]
```

**pandas 방식 - `how="inner"`**

```python
print(pd.merge(log, master, on="설비", how="inner"))
```

결과:

```
   샷 설비  담당    연도
0  1  A  1반  2018
1  2  B  2반  2020
2  3  A  1반  2018
```

C가 사라졌어요. `how`에 무엇을 주느냐에 따라 **남는 줄이 달라져요.** 네 가지를 다 세어 봐요.

```python
for how in ["inner", "left", "right", "outer"]:
    print(how, len(pd.merge(log, master, on="설비", how=how)))
```

결과:

```
inner 3
left 4
right 4
outer 5
```

| how | 남기는 것 | 남는 줄 | 줄 수 |
|---|---|---|---|
| `inner` | 양쪽에 **다 있는** 키만 | A, B, A | 3 |
| `left` | 왼쪽(log) 줄은 **전부** | A, B, A, C(빈 칸) | 4 |
| `right` | 오른쪽(master) 줄은 **전부** | A, A, B, D(빈 칸) | 4 |
| `outer` | 양쪽 **전부** | A, A, B, C, D | 5 |

**함정 ⑤예요.** `how`를 안 적으면 어떻게 될까요?

```python
print(len(pd.merge(log, master, on="설비")))
```

결과:

```
3
```

안 적으면 `inner`예요 (pandas 공식 문서의 기본값, 참고 자료 2). **짝 못 찾은 줄이 오류도 경고도 없이 사라져요.** 그래서 `how`는 늘 적어요. 어느 걸 쓸지는 질문이 정해요. "모든 샷에 설비 정보를 붙여라"면 `left`예요.

---

**하려는 일 ③:** 붙인 뒤에 **어느 줄이 어디서 왔는지** 보고 싶어요.

```python
chk = pd.merge(log, master, on="설비", how="outer", indicator=True)
print(chk)
```

결과:

```
     샷 설비   담당      연도      _merge
0  1.0  A   1반  2018.0        both
1  3.0  A   1반  2018.0        both
2  2.0  B   2반  2020.0        both
3  4.0  C  NaN     NaN   left_only
4  NaN  D   3반  2024.0  right_only
```

```python
print(chk["_merge"].value_counts().to_dict())
```

결과:

```
{'both': 3, 'left_only': 1, 'right_only': 1}
```

- `indicator=True`를 주면 `_merge` 열이 생겨요. `both` = 양쪽에 다 있음, `left_only` = 왼쪽에만, `right_only` = 오른쪽에만.
- 검산: inner 3 + left_only 1 = left 4 / inner 3 + right_only 1 = right 4 / 3 + 1 + 1 = outer 5. **숫자가 다 맞아요.**

---

**하려는 일 ④:** 위 결과에서 연도가 `2018.0`, 샷이 `1.0`으로 찍혔어요. 왜 소수가 됐는지 알고 싶어요.

```python
left = pd.merge(log, master, on="설비", how="left")
print(master["연도"].dtype, "->", left["연도"].dtype)
print(left["연도"].tolist())
```

결과:

```
int64 -> float64
[2018.0, 2020.0, 2018.0, nan]
```

**함정 ⑥이에요.** `int64`는 정수 열, `float64`는 소수 열이에요. 02 K2에서 배열은 자료형이 하나뿐이었죠. `nan`은 소수 종류라서, 정수 열에 빈 칸이 하나라도 생기면 **열 전체가 소수 열**이 돼요. K3에서 `pd.Series([250, 310, None, 330])`이 `250.0`이 된 것과 같아요.

```python
print(pd.Series([2018, 2020]).dtype)
print(pd.Series([2018, None]).dtype)
print(2018 == 2018.0)
```

결과:

```
int64
float64
True
```

값(2018 == 2018.0)은 같고 찍히는 모양만 바뀌어요. 보기 싫으면 `astype("Int64")`(대문자 I)로 되돌려요 (07단원).

---

**하려는 일 ⑤:** 대장에 **같은 설비가 두 줄** 적혀 있으면 어떻게 될까요?

**01 방식 - 딕셔너리는 뒤에 적은 값만 남아요**

```python
team2 = {"A": "1반", "A": "4반", "B": "2반"}
print(team2)
```

결과:

```
{'A': '4반', 'B': '2반'}
```

딕셔너리는 같은 이름을 두 번 적으면 **조용히 뒤의 값으로 덮어써요.** "1반"이 사라졌어요.

**pandas 방식 - merge는 줄이 곱해져요**

```python
dup = pd.DataFrame({"설비": ["A", "A", "B"], "담당": ["1반", "4반", "2반"]})
print(pd.merge(log, dup, on="설비", how="inner"))
```

결과:

```
   샷 설비  담당
0  1  A  1반
1  1  A  4반
2  2  B  2반
3  3  A  1반
4  3  A  4반
```

**함정 ⑦이에요.** 샷 1과 샷 3이 **두 번씩** 나와요. 대장의 A 두 줄과 각각 짝을 지었어요. 로그 4줄(그중 짝 있는 3줄)이 5줄이 됐어요. 이대로 평균을 내면 A가 두 번 세어져요. 01 방식은 하나를 잃고, merge는 줄을 늘려요. 둘 다 오류가 안 나요.

미리 막는 법 ① - 대장의 줄 수와 키 종류 수를 비교해요 (04의 `nunique`).

```python
print(len(dup), dup["설비"].nunique())
```

결과:

```
3 2
```

줄 수 3, 종류 2. 다르면 키가 겹친 거예요.

미리 막는 법 ② - `validate="many_to_one"`을 주면 겹칠 때 멈춰요.

```python
print(pd.merge(log, dup, on="설비", how="inner", validate="many_to_one"))
```

결과 (오류 메시지의 끝부분. 이 오류는 메시지가 여러 줄이에요):

```
pandas.errors.MergeError: Merge keys are not unique in right dataset; not a many-to-one merge

Duplicates in right:
 설비
 A ...
```

- 첫 줄 = "오른쪽 표(대장)의 키가 하나씩이 아니라서, many-to-one merge가 아니다".
- `Duplicates in right:` 아래에 겹친 키가 적혀요. 여기서는 설비 `A`예요.
- 메시지 맨 앞의 `pandas.errors.`는 "pandas가 만든 오류"라는 뜻이에요. 오류 이름은 `MergeError`예요.

`many_to_one` = "왼쪽 키는 여러 번 나와도 되고, 오른쪽(대장) 키는 하나씩이어야 한다"는 검사예요 (참고 자료 2). "오른쪽 표의 키가 하나씩이 아니다"라고 알려 줘요.

---

**하려는 일 ⑥:** 화면으로는 똑같은 설비 이름인데 안 붙는 줄이 있어요. 왜 그런지 알고 싶어요.

**01 방식 - 뒤에 빈칸 하나가 있으면 다른 글자예요**

```python
print("A " == "A")
print(repr("A "), repr("A"))
```

결과:

```
False
'A ' 'A'
```

`repr(값)`은 따옴표까지 찍어서 끝의 공백이 보여요 (03 실습 파일 0번에서 본 것).

**pandas 방식 - 오류 없이 조용히 안 붙어요**

```python
log2 = pd.DataFrame({"샷": [1, 2], "설비": ["A ", "B"]})
r = pd.merge(log2, master, on="설비", how="left", indicator=True)
print(r[["샷", "설비", "담당", "_merge"]])
```

결과:

```
   샷  설비   담당     _merge
0  1  A   NaN  left_only
1  2   B   2반       both
```

**함정 ⑧이에요.** `"A "`(뒤에 빈칸)는 대장의 `"A"`와 짝이 안 돼서 `left_only`예요. 화면에서는 공백이 안 보여요. 설비 열을 `repr`로 하나씩 찍어 봐요.

```python
shown = []
for v in log2["설비"]:
    shown.append(repr(v))    # 따옴표와 공백까지 보이게
print(shown)
# ↑ 위 코드를 한 줄로 줄이면 (실습 파일에서는 이렇게 써요):
# print([repr(v) for v in log2["설비"]])
# [한 줄로 바꾸는 순서]
#   ① .append( ) 괄호 안에 있던 것을 맨 앞에   → repr(v)
#   ② for 줄을 콜론(:) 빼고 그 뒤에           → for v in log2["설비"]
#   ③ 전체를 대괄호 [ ] 로 감싸요             → [repr(v) for v in log2["설비"]]
#   빈 리스트를 만드는 줄(shown = [])과 .append( ) 는 [ ] 가 대신 해 줘요.
#   마지막으로 print(shown) 에서 shown 자리에 그 [ ... ] 를 그대로 넣으면 원래 한 줄이 돼요.
```

결과:

```
["'A '", "'B'"]
```

`'A '`에 공백이 보여요. 글자 양쪽 끝 공백은 `.str.strip()`으로 떼요.

```python
log2["설비"] = log2["설비"].str.strip()
print(pd.merge(log2, master, on="설비", how="left", indicator=True)["_merge"].tolist())
```

결과:

```
['both', 'both']
```

떼고 나니 둘 다 `both`예요. `.str`은 글자 열에 글자 기능을 붙여 쓰는 입구예요. **안 붙은 줄이 0이 될 때까지 `indicator`로 다시 세요.**

**나란히 비교**

| 하려는 일 | 01 방식 | pandas `merge` |
|---|---|---|
| 줄마다 대장 정보 붙이기 | `for` + `team.get(row[1])` + `row + [...]` | `pd.merge(log, master, on="설비", how="left")` |
| 짝 없는 줄 버리기 | `if row[1] in team:` | `how="inner"` (안 적으면 이것) |
| 어디서 온 줄인지 | - | `indicator=True` → `_merge` 열 |
| 짝이 없을 때 | `None` | `NaN` (정수 열은 소수 열이 돼요) |
| 대장 키가 겹치면 | 딕셔너리가 뒤의 값으로 덮어씀 | 줄이 곱해짐 → `validate="many_to_one"` |
| 공백 하나 | `"A " == "A"` → False | 조용히 `left_only` → `.str.strip()` |

실습 파일의 진짜 코드 (13~18번 섹션, 실습 ③):

```python
joined = pd.merge(shot, master, on="설비ID")                                  # 13   (185, 12)
joined["형체력비율"] = (joined["형체력"] / joined["정격형체력"] * 100).round(1)   # 13-2
checked = pd.merge(shot, master, on="설비ID", how="outer", indicator=True)    # 14-1
pd.merge(shot, dup, on="설비ID", how="inner", validate="many_to_one")         # 16-2 MergeError
fixed["설비ID"] = fixed["설비ID"].str.strip()                                  # 18-2
full_log = pd.merge(shot, master, on="설비ID", how="left", indicator=True)    # 실습 ③ ①
over = full_log["형체력"] > full_log["정격형체력"]                              # 실습 ③ ③
```

- 13: 열 수는 로그 8 + 대장 5 - 겹치는 키 1 = **12열**이에요. 줄 수는 200이 아니라 **185줄**이에요. `how`를 안 적어서 `inner`가 됐고, 대장에 없는 `DIE-C-01` 15줄이 사라졌어요.
- 13-1: 대장에 한 번 적힌 `DIE-A-01`의 정격형체력이 붙인 표에는 63번 적혀요. 로그 줄마다 복사됐어요.
- 13-2: 붙인 덕분에 `형체력 / 정격형체력 × 100`을 계산할 수 있어요. 열과 열을 나누면 줄마다 짝지어 계산해요 (02 K1의 묶음 계산). 첫 줄 92.1%, 평균 103.1%.
- 14: 진짜 데이터는 inner 185 / left 200 / right 186 / outer 201줄. `indicator`로 보면 both 185 · left_only 15 · right_only 1.
- 실습 ③ ③: 형체력 > 정격형체력은 **열과 열**을 비교한 조건이에요. 줄마다 짝지어 비교해서 역시 True/False 목록이 나와요 (K3). 74줄.

### K8. `concat` - 같은 모양의 표를 위아래로 쌓기

**하려는 일 ①:** 1월 로그와 2월 로그처럼 **열이 같은 표**를 하나로 모으고 싶어요.

**01 방식 - 리스트의 `+`는 이어 붙이기 (02 K1)**

```python
jan_rows = [[1, 250], [2, 260]]     # [샷, 형체력]
feb_rows = [[3, 270], [4, 280]]
all_rows = jan_rows + feb_rows
print(all_rows)
print(all_rows[2])
```

결과:

```
[[1, 250], [2, 260], [3, 270], [4, 280]]
[3, 270]
```

**03 방식 - NumPy `vstack` (03 K2)**

```python
import numpy as np

print(np.vstack([np.array(jan_rows), np.array(feb_rows)]))
```

결과:

```
[[  1 250]
 [  2 260]
 [  3 270]
 [  4 280]]
```

**pandas 방식 - `pd.concat([표, 표])`**

```python
import pandas as pd

jan = pd.DataFrame({"샷": [1, 2], "형체력": [250, 260]})
feb = pd.DataFrame({"샷": [3, 4], "형체력": [270, 280]})
both = pd.concat([jan, feb])
print(both)
```

결과:

```
   샷  형체력
0  1  250
1  2  260
0  3  270
1  4  280
```

- 표들을 **목록 `[ ]`에 담아** 넘겨요 (`np.vstack`과 같은 모양). 셋, 넷도 한 번에 쌓을 수 있어요.
- 이름표가 `0, 1, 0, 1`로 **겹쳤어요.** 두 표 다 0부터 시작했고, 쌓을 때 이름표가 그대로 따라왔어요 (K5와 같은 이유).

01 리스트는 `all_rows[2]`가 세 번째 줄이었어요. pandas에서 `loc[0]`을 하면요?

```python
print(both.loc[0])
```

결과:

```
   샷  형체력
0  1  250
0  3  270
```

이름표 0이 두 줄이라 **두 줄**이 나왔어요. 오류는 안 나요. `ignore_index=True`를 주면 0부터 다시 매겨요.

```python
print(pd.concat([jan, feb], ignore_index=True))
```

결과:

```
   샷  형체력
0  1  250
1  2  260
2  3  270
3  4  280
```

`ignore_index=True` = "쌓는 방향의 이름표는 무시하고 0, 1, ..., n-1로 새로 매겨라" (참고 자료 4). K5의 `reset_index(drop=True)`를 쌓으면서 바로 한 것과 같아요.

---

**하려는 일 ②:** 3월 표에는 형체력 열이 없어요. 그래도 쌓으면 어떻게 될까요?

03 K2에서는 길이가 다른 배열을 `vstack`하면 `ValueError`로 멈췄어요. pandas는요?

```python
mar = pd.DataFrame({"샷": [5, 6]})
mixed = pd.concat([jan, mar], ignore_index=True)
print(mixed)
print(mixed.isna().sum().sum())
```

결과:

```
   샷    형체력
0  1  250.0
1  2  260.0
2  5    NaN
3  6    NaN
2
```

- `mar`에는 형체력 열이 없어서 그 자리가 빈 칸으로 채워졌어요. **오류는 안 나요.** 형체력도 소수 열이 됐어요 (K7 함정 ⑥).
- `isna().sum().sum()`은 두 단계예요. ① `isna().sum()` 열마다 빈 칸 수 ② 한 번 더 `.sum()` 그걸 다 더한 표 전체 빈 칸 수 → 2.

**concat 뒤에는 열 수와 빈 칸 수**를, **merge 뒤에는 줄 수**를 세요.

**나란히 비교**

| | 01 리스트 | 03 NumPy | pandas `concat` |
|---|---|---|---|
| 위아래로 잇기 | `jan_rows + feb_rows` | `np.vstack([a, b])` | `pd.concat([jan, feb])` |
| 번호 | 0부터 다시 | 0부터 다시 | 이름표가 그대로 따라옴 → `ignore_index=True` |
| 열(칸) 수가 다르면 | 그냥 이어져요 | `ValueError` | 빈 칸으로 채워요 (오류 없음) |

| | `merge` (K7) | `concat` (K8) |
|---|---|---|
| 하는 일 | 키로 짝지어 **옆에** 붙여요 | 같은 모양의 표를 **아래에** 이어요 |
| 늘어나는 것 | 열 (줄은 그대로여야 정상) | 줄 (열은 그대로) |
| 붙인 뒤 셀 것 | 줄 수 | 열 수와 빈 칸 수 |

실습 파일의 진짜 코드 (19번 섹션):

```python
part1 = small.iloc[:3]
part2 = small.iloc[-2:]
stacked = pd.concat([part1, part2])                              # 19   이름표 [0, 1, 2, 28, 29]
print("    ignore_index=True 로 주면:", pd.concat([part1, part2], ignore_index=True).index.tolist())  # [0, 1, 2, 3, 4]
mixed = pd.concat([small.iloc[:2], short], ignore_index=True)    # 19-1 빈 칸 4개
side = pd.concat([left_part, right_part], axis=1)                # 19-2 좌우로
```

- 19: 앞 3줄 + 뒤 2줄 → `(5, 8)`, 이름표 `[0, 1, 2, 28, 29]`가 따라와요.
- 19-1: 형체력·품질등급을 뺀 6열 표를 쌓으면 `(4, 8)`, 빈 칸 4개가 조용히 생겨요. `shape`만 봐서는 몰라요.
- 19-2: `axis=1`은 좌우로 붙이기예요. **순서가 아니라 이름표로** 짝을 맞춰서, 이름표가 0·1·2와 27·28·29로 어긋나면 3줄 + 3줄이 6줄이 되고 빈 칸이 생겨요. 키가 있으면 좌우로 붙일 때는 merge가 더 안전해요.
- 19-3: `join`은 "이름표로 붙이는 merge"예요. 이름만 알아 둬요 (더 알고 싶으면). 경로를 잇는 `os.path.join`과는 다른 함수예요.

---

## 실습 파일 내용 정리

**실습 파일을 열지 않아도 돼요.** 실습 파일이 섹션마다 무엇을 하고 어떤 결과가 나오는지 정리했어요. **⭐ 표시가 꼭 이해하고 넘어갈 내용**이에요. 나머지는 가볍게 읽고 넘어가도 돼요. 결과는 이번에 실습 파일을 처음부터 끝까지 실행해서 확인했어요 (pandas 3.1.1).

| 섹션 | 한 줄로 | 쓰는 핵심 코드 | 꼭 볼 결과 |
|---|---|---|---|
| 맨 위 | `import`, `dp()`, `OUT` 폴더 만들기 | - | - |
| 0 | 표 셋을 열고 설비ID 어긋남 보기 | 04 복습 | `DIE-C-01`은 로그에만, `DIE-D-01`은 대장에만 |
| ⭐ 1 | `loc`으로 줄·열·칸 고르기 (`at`까지) | K1 | `loc[0:2]`가 3줄 |
| 2 | `iloc`으로 번호로 고르기 (`iat`까지) | K2 | `iloc[-1]`의 샷 30 |
| ⭐ 3 | 같은 `0:5`인데 6줄과 5줄 (함정 ①) | K2 | 6 줄 / 5 줄, 오류 넷 |
| ⭐ 4 | 거르면 이름표가 따라온다 (함정 ②) | K5 | 이름표 `[4, 9, 14, 19, 24, 29]` |
| 실습 ① | 같은 구간을 네 가지 방법으로 뽑기 | K1, K2, K5 | `loc[10:14]` = `iloc[10:15]` |
| ⭐ 5 | 조건이 만드는 True/False 목록, 빈 칸은 양쪽에서 빠짐 | K3 | 80 + 106 = 186 ≠ 200 |
| 6 | 마스크로 줄 고르기, 거른 표는 새 표 | K3 | `~mask`로 세면 80 + 120 = 200 |
| ⭐ 7 | `and`는 오류, 괄호 빼도 오류 (함정 ③) | K4 | `ValueError` / `TypeError` / 77 줄 |
| 8 | `between` · `isin` · `.str` | K4 | 대장에 없는 설비 15줄 |
| 9 | `query` - 조건을 글자로 적기 | (더 알고 싶으면) | 따옴표 안에서는 `and` |
| ⭐ 10 | `sort_values` - 줄이 통째로 움직임 | K6 | 맨 위 샷 172 (384.0) |
| ⭐ 11 | 빈 칸은 맨 뒤로, 같은 값 순서는 모름 (함정 ④) | K6 | 뒤 3줄 `[nan, nan, nan]` |
| 12 | `sort_index` · `nlargest` · `nsmallest` · `keep` | K6 | `keep='all'`이면 6줄 |
| ⭐ 실습 ② | 조건 + 정렬로 불량 점검표 만들고 저장 | K3, K4, K6 | 8줄, 8 + 9 + 3 = 20 |
| ⭐ 13 | `merge`로 대장 붙이기 | K7 | (185, 12), 8 + 5 - 1 = 12열 |
| ⭐ 14 | `how` 네 가지 (함정 ⑤) | K7 | 185 / 200 / 186 / 201 |
| 15 | 2024가 2024.0이 됨 (함정 ⑥) | K7 | left · outer 뒤 `float64` |
| 16 | 키가 중복이면 줄이 곱해짐 (함정 ⑦) | K7 | 185 → 248, `MergeError` |
| 17 | 키 이름이 다를 때 · 열 이름이 겹칠 때 | (더 알고 싶으면) | `형체력_x`, `형체력_y` |
| 18 | 안 보이는 공백 하나 (함정 ⑧) | K7 | 붙은 줄 2 → 3 → 4 |
| 19 | `concat`으로 쌓기 · 좌우로 붙이기 · `join` | K8 | 이름표 `[0, 1, 2, 28, 29]` |
| ⭐ 실습 ③ | 대장 붙여 정격 초과 점검표 + 검산 세 줄 | K3, K6, K7 | 74줄, 검산 세 줄 다 True |
| 20 | 정리 - 함정 여덟 개 복습 | - | 읽기만 |

아래는 ⭐ 섹션과 헷갈리기 쉬운 섹션만 짧게 풀었어요. 전체 출력은 실습 파일의 `[실제 화면]` 상자에 있어요.

### 0. 두 표의 설비ID 맞춰 보기

```
로그에만 있는 것: ['DIE-C-01']
대장에만 있는 것: ['DIE-D-01']
```

```python
print("    로그에만 있는 것:", sorted(set(shot["설비ID"]) - set(master["설비ID"])))
```

안쪽부터 읽어요.

| 단계 | 코드 | 뜻 |
|---|---|---|
| 1 | `set(shot["설비ID"])` | 로그에 나온 설비 이름을 중복 없이 모은 묶음 (다섯 개) |
| 2 | `set(master["설비ID"])` | 대장의 설비 이름 묶음 (다섯 개) |
| 3 | `앞 묶음 - 뒤 묶음` | 앞에는 있고 뒤에는 없는 이름만 남겨요. 숫자 빼기가 아니에요 |
| 4 | `sorted(...)` | 가나다순 리스트로 세워요. 묶음(set)은 순서가 없어서 화면이 매번 같게 나오게 하려고요 |

8번·14번에서 같은 확인을 pandas 방식(`isin`, `indicator`)으로 해요.

0-3번의 `small[0:3]`은 대괄호에 구간을 준 거예요. 04까지 배운 대괄호로도 앞 3줄은 나오지만, "불량인 줄"이나 "이름표가 10인 줄"은 못 골라요. 그래서 1번부터 `loc` · `iloc`을 배워요.

### 1~2. `at`과 `iat`은 칸 하나 전용

`small.at[0, "형체력"]`은 `small.loc[0, "형체력"]`과 같은 258.0을 줘요. `iat`은 그 번호 버전이에요 (`small.iat[0, 6]`). `loc` · `iloc`만 써도 충분해요.

### 3. 같은 `0:5`인데 6줄과 5줄 (함정 ①)

```
loc[0:5]  : 6 줄
iloc[0:5] : 5 줄
```

K2 그대로예요. 오류 없이 한 줄만 달라서 알아채기 어려워요. 피하는 법은 세 가지예요. ① 고른 다음 `len()`이나 `.shape`로 줄 수를 찍는다. ② 구간은 `iloc`으로 고른다. ③ `loc`에는 구간 대신 목록 `[...]`을 준다.

### 4. 거르면 이름표가 따라온다 (함정 ②)

불량 6줄의 이름표가 `[4, 9, 14, 19, 24, 29]`예요. 그래서 `bad.loc[0]`은 `KeyError : 0`이고, 첫 줄은 `bad.iloc[0]`(샷 5)이에요. 4-2번은 이름표 4가 있는 2줄짜리 표에서 `loc[4]`가 **오류 없이** 첫 줄을 주는 장면이에요 (K5).

### 5~6. 빈 칸은 양쪽에서 빠지고, `~`는 빈 칸을 반대쪽에 넣는다

```
형체력 > 300  : 80 줄
형체력 <= 300 : 106 줄
두 개를 더하면: 186 줄
표의 줄 수는  : 200 줄
형체력의 빈 칸: 14 개
```

- 5-2: `isna()` 14 + `notna()` 186 = 200. "비었나 / 안 비었나"는 합이 맞아요.
- 6-2: `shot.loc[~mask]`는 120줄이라 80 + 120 = 200이에요. `<= 300`(106줄)과 14줄 차이예요 (K3 하려는 일 ⑤).
- 6-3: `part = shot.loc[mask]`에서 `part["형체력"] = 0.0`으로 고쳐도 원본 그 줄은 `[363.0, 352.0, 361.0]` 그대로예요. 오류도 경고도 없어요 (더 알고 싶으면 - pandas 3).

### 7. `and`는 오류, 괄호를 빼도 오류 (함정 ③)

```
① and 로 엮으면 -> ValueError
   The truth value of a Series is ambiguous.
② & 는 썼는데 괄호를 빼면 -> TypeError
   Cannot perform 'rand_' with a dtyped [float64] array and scalar of type [bool]
③ 괄호 + & 로 쓰면 -> 77 줄
```

K4 그대로예요. 실습 파일은 `str(e).split(". ")[0] + "."`로 메시지의 첫 문장만 찍어요. 메시지에 `rand_`가 보이면 괄호를 빠뜨린 거예요.

### 10~12. 정렬 - 줄이 통째로, 빈 칸은 맨 뒤로 (함정 ④)

- 10: 형체력 큰 순 맨 위는 샷 172(384.0)예요. 이름표는 `[171, 169, 166, 179, 168]`로 뒤섞여요.
- 10-3: `sort_values(["품질등급", "형체력"], ascending=[True, False])` → 불량 안에서 형체력 381, 372, 370 ... 순이에요. 등급만으로 정렬하면 같은 등급 안 형체력 순서가 `[237.0, 372.0, 222.0, ...]`처럼 정해지지 않아요.
- 11: 작은 순 정렬의 뒤 3줄이 `[nan, nan, nan]`(샷 188, 189, 190)이에요. `na_position="first"`를 주면 빈 칸이 맨 앞으로 와요.
- 11-2: 등급으로 정렬하면 기본 정렬 앞 6줄 샷은 `[200, 199, 181, 183, 184, 185]`, `kind="stable"`은 `[181, 182, 183, 184, 185, 186]`이에요.
- 12-2: 5등 자리에 동점(382)이 몰려 `keep="all"`이면 6줄이에요.

### 실습 ② - 불량 점검표

"불량이면서 비스킷두께 15 초과"는 8줄이에요. 가장 중요한 줄은 ④예요.

```
쪼개서 더해 보면: 초과 8 + 이하 9 + 빈 칸 3 = 20
~ 로 세면: 초과 8 + 그 반대 12 = 20
```

같은 불량 20줄도 어떻게 묻느냐에 따라 8 + 9 + 3이 되기도, 8 + 12가 되기도 해요. "두께 정상 12건"이라고 쓰면 두께를 안 잰 3건이 섞여요.

- ③은 같은 8을 다른 길로 한 번 더 세요. 불량만 먼저 고른 표(`only_bad`, 20줄)에 두께 조건을 다시 걸어서 `(only_bad["비스킷두께"] > 15).sum()`이 8이면 ①과 같아요.
- ⑤ 저장은 `to_csv(..., index=False, encoding="utf-8-sig")`예요. `index=False`를 빼면 다시 읽을 때 `Unnamed: 0` 열이 생겨 (8, 9)가 돼요 (04 K8).

### 13. `merge`로 대장 붙이기

- 열 수: 로그 8 + 대장 5 - 겹치는 키 1 = **12열**. 이 계산과 다르면 열 이름이 겹친 거예요 (17번).
- 줄 수: `how`를 안 적어서 `inner` → **185줄**. 대장에 없는 `DIE-C-01` 15줄이 사라졌어요.
- 13-2: 형체력비율 평균 103.1%, 100을 넘는 줄 74줄. 실습 파일 주석은 두 열의 단위가 같은지 원 자료로 확인되지 않았다고 적어 둬요. 이 비율을 바로 결론으로 쓰지 마세요.
- 13-3: `pd.merge(shot, master, ...)`와 `shot.merge(master, ...)`는 같은 결과예요 (`True`). 06단원은 뒤쪽 모양을 써요.

### 14. `how` 네 가지 (함정 ⑤)

```
how='inner ' -> (185, 12)
how='left  ' -> (200, 12)
how='right ' -> (186, 12)
how='outer ' -> (201, 12)
```

`indicator=True`로 보면 `both 185 · left_only 15 · right_only 1`이에요. 185 + 15 = 200, 185 + 1 = 186, 185 + 15 + 1 = 201. 8-1번에서 **합치기 전에** `isin`으로 센 "대장에 없는 설비 15줄"과도 같아요. **합치기 전에 세고, 합친 뒤에 또 세서 맞춰 보는 것**이 안전한 순서예요.

`'%-6s' % how`는 6칸을 잡고 왼쪽에 붙인 글자라서 `'inner '`처럼 뒤에 공백이 붙어 찍혀요.

### 15. 2024가 2024.0이 된다 (함정 ⑥)

빈 칸이 0개인 `inner` · `right`는 도입연도가 `int64` 그대로, 빈 칸이 15개 생긴 `left` · `outer`는 `float64`예요. outer의 마지막 줄(DIE-D-01)은 로그에 없어서 샷이 빈 칸이고, 그래서 샷 열도 `1.0`처럼 찍혀요. 15-2: `pd.Series([1, 2, None]).dtype`은 `float64`, 글자 열에 빈 칸을 넣으면 `str` 그대로예요. `astype("Int64")`로 `[2018, 2019, 2020, 2021, 2024]`처럼 되돌려요.

### 16. 키 중복 (함정 ⑦)

대장에 `DIE-A-01`을 한 줄 더 넣은 설명용 표로 붙이면 185줄이 **248줄**이 돼요 (185 + DIE-A-01의 63줄). 샷 1번이 결과에 2번 나와요(1반, 4반). 막는 법은 K7과 같아요. `len == nunique` 확인(6 ≠ 5), 또는 `validate="many_to_one"` → `MergeError`. 깨끗한 대장에 같은 `validate`를 걸면 그대로 (185, 12)예요.

### 18. 안 보이는 공백 (함정 ⑧)

실제 데이터에는 공백이 없어요 (확인한 두 줄이 빈 대괄호 `[]`). 그래서 설명용 표를 만들어요. 공백(`"DIE-A-01 "`)과 소문자(`"die-b-01"`) 두 가지 문제가 있어서, 붙은 줄이 처음 2 → `.str.strip()` 뒤 3 → `.str.upper()`(대문자로) 뒤 4로 하나씩 늘어요. **안 붙은 줄이 0이 될 때까지 `indicator`로 다시 세요.**

18번 첫 줄의 `[v for v in shot["설비ID"].unique() if v != v.strip()]`은 한 줄 코딩이에요. 풀어 쓰면 이래요.

```python
spaced_ids = []
for v in shot["설비ID"].unique():   # 설비 이름 다섯 개를 하나씩
    if v != v.strip():              # 공백을 뗀 것과 다르면 = 앞뒤에 공백이 있으면
        spaced_ids.append(v)
print(spaced_ids)
# ↑ 한 줄로 줄이면 (실습 파일에서는 이렇게 써요):
# print([v for v in shot["설비ID"].unique() if v != v.strip()])
# [한 줄로 바꾸는 순서]
#   ① .append( ) 괄호 안에 있던 것을 맨 앞에   → v
#   ② for 줄을 콜론(:) 빼고 그 뒤에           → for v in shot["설비ID"].unique()
#   ③ if 줄을 콜론(:) 빼고 맨 뒤에            → if v != v.strip()
#   ④ 전체를 대괄호 [ ] 로 감싸요
```

실습 파일 결과는 `[]`(공백 있는 이름이 없음)예요.

### 19. `concat` - 좌우로 붙일 때는 이름표로 짝을 맞춘다

K8에서 정리한 그대로예요. 19-4번의 네 줄(같은 모양 → concat, 정보를 더함 → merge, concat 뒤엔 열 수와 빈 칸 수, merge 뒤엔 줄 수)이 K8의 비교 표예요.

### 실습 ③ - 대장 붙여 정격 초과 점검표

```
① shape (200, 12) / 원래 로그 (200, 8)
② 짝 못 찾은 줄 15 줄 / 설비 ['DIE-C-01']
③ 정격 초과 74 줄 / 형체력이 빈 칸인 줄이 들어갔나: False
⑤ 담당반별 줄 수: {'1반': 111, '2반': 74}
   담당반이 빈 칸인 줄: 15 줄
   빈 칸까지 세려면   : {'1반': 111, '2반': 74, nan: 15}
⑥ 검산 1·2·3 모두 True
⑦ 저장 후 다시 읽은 shape: (74, 13)
```

- ① "모든 샷을 남겨라"라서 `how="left"` → (200, 12). `indicator=True`로 붙인 `_merge` 열은 `drop(columns=["_merge"])`로 빼고 셌어요.
- ③ 형체력 > 정격형체력은 **열과 열** 비교예요. 빈 칸 줄은 크기 비교에서 빠져요 (K3).
- ④ 초과량 큰 순 앞 5줄의 샷은 `[172, 163, 169, 170, 142]`, 형체력 큰 순은 `[172, 163, 167, 169, 170]`이에요. 샷 167은 형체력 382로 상위지만 DIE-B-01이라 정격이 320, 초과량은 62예요. **대장을 붙여야 보이는 차이**예요. 102.0이 세 줄이라 `kind="stable"`로 순서를 고정했어요.
- ④에서 새 열은 `check["초과량"] = (check["형체력"] - check["정격형체력"]).round(1)`로 만들어요. 그래서 `check = full_log.loc[over].copy()`처럼 `.copy()`를 붙였어요 (6-3번).
- ⑤ `value_counts()`는 빈 칸을 안 세서 111 + 74 = 185예요. `value_counts(dropna=False)`라야 nan 15까지 세어 200이 돼요.
- ⑥ 검산 세 줄이 다 True여야 해요. merge는 틀려도 오류를 안 내기 때문이에요.

### 20. 정리 - 함정 여덟 개

| 함정 | 장면 | 피하는 법 | K |
|---|---|---|---|
| ① | `loc[0:5]`는 6줄, `iloc[0:5]`는 5줄 | 줄 수를 센다 | K2 |
| ② | 거르면 이름표가 따라온다 | 첫 줄은 `iloc[0]` | K5 |
| ③ | `and`는 `ValueError`, 괄호 빼면 `TypeError` | `(조건) & (조건)` | K4 |
| ④ | 빈 칸은 정렬에서 맨 뒤로 | `max` · `nlargest`로 묻는다 | K6 |
| ⑤ | `how` 하나로 줄 수가 185·200·186·201 | `how`를 항상 적는다 | K7 |
| ⑥ | 2024가 2024.0이 된다 | `dtype`을 본다 | K7 |
| ⑦ | 키가 중복이면 185가 248이 된다 | `validate`를 붙인다 | K7 |
| ⑧ | 공백 하나로 조용히 안 붙는다 | `indicator`로 센다 | K7 |

여덟 중 ③만 오류가 나고, 나머지 일곱은 오류 없이 지나가요. 그래서 이 단원에서 가장 중요한 기술은 `loc`이나 `merge`보다 **세는 습관**이에요.

> 실습 파일 끝에는 숙제가 따로 없어요. 확인 문제 파일이 그 역할을 해요.

---

## 스스로 확인하기

### 말로 답하기

**1.** `small.loc[3:6]`과 `small.iloc[3:6]`은 각각 몇 줄인가요? (`small`의 이름표는 0~29 차례예요)

<details><summary>정답 보기</summary>

`loc[3:6]`은 이름표 3, 4, 5, 6 → **4줄**이에요. `iloc[3:6]`은 자리 3, 4, 5 → **3줄**이에요. `loc`만 끝을 넣어요 (K2, 함정 ①).

</details>

**2.** 불량 줄만 거른 표 `bad`의 첫 줄을 꺼내려고 `bad.loc[0]`을 썼더니 `KeyError: 0`이 났어요. 왜 그런가요? 어떻게 고치나요?

<details><summary>정답 보기</summary>

거르면 원래 이름표가 따라와서 `bad`의 이름표가 `[4, 9, 14, ...]`로 시작해요. 이름표 0이 없어요. 첫 줄은 `bad.iloc[0]`으로 꺼내요. 또는 `bad.reset_index(drop=True)`로 다시 매긴 뒤 `loc[0]`을 써요 (K5, 함정 ②).

</details>

**3.** 형체력이 300보다 큰 줄(80)과 300 이하인 줄(106)을 더하면 186이에요. 로그는 200줄이에요. 14줄은 어디로 갔나요? `~(형체력 > 300)`으로 세면 몇 줄일까요?

<details><summary>정답 보기</summary>

형체력이 **빈 칸**인 14줄이에요. 빈 칸은 `> 300`에도 `<= 300`에도 False라서 양쪽에서 다 빠져요. `shot["형체력"].isna().sum()`이 14예요. `~(형체력 > 300)`은 빈 칸까지 True가 되어 106 + 14 = **120줄**이에요 (K3).

</details>

**4.** 로그 200줄에 대장을 `pd.merge(shot, master, on="설비ID")`로 붙였더니 185줄이 됐어요. 오류는 없었어요. 무슨 일이 일어난 건가요? 모든 샷을 남기려면요?

<details><summary>정답 보기</summary>

`how`를 안 적어서 기본값 `inner`가 됐어요. 대장에 없는 `DIE-C-01`의 15줄이 짝을 못 찾아 조용히 사라졌어요. 모든 샷을 남기려면 `how="left"`를 써요 → 200줄. `indicator=True`를 켜면 `left_only` 15로 확인할 수 있어요 (K7, 함정 ⑤).

</details>

**5.** 1월 표(이름표 0, 1)와 2월 표(이름표 0, 1)를 `pd.concat([jan, feb])`로 쌓았더니 `loc[0]`이 두 줄을 줬어요. 왜 그런가요? 어떻게 고치나요?

<details><summary>정답 보기</summary>

쌓을 때 원래 이름표가 그대로 따라와서 이름표가 `0, 1, 0, 1`로 겹쳤어요. 이름표 0이 두 줄이라 `loc[0]`이 둘 다 줘요. `pd.concat([jan, feb], ignore_index=True)`로 0부터 다시 매겨요 (K8).

</details>

### 코드로 풀기

코드 문제는 따로 파일로 준비돼 있어요. **[`데이터분석_실습/05_Pandas_고르기_정렬_합치기_문제.py`](../데이터분석_실습/05_Pandas_고르기_정렬_합치기_문제.py)** 를 열어서 풀어 보세요. 9문제가 쉬운 것부터 어려운 것 순서로 있고, 문제마다 연습하는 K번호가 적혀 있어요.

- 실행: `py 데이터분석_실습/05_Pandas_고르기_정렬_합치기_문제.py`
- 정답: [`데이터분석_실습/05_Pandas_고르기_정렬_합치기_정답.py`](../데이터분석_실습/05_Pandas_고르기_정렬_합치기_정답.py) (해설 포함)
- 손 풀기가 먼저 필요하면 [`데이터분석_실습/05_Pandas_따라치기.py`](../데이터분석_실습/05_Pandas_따라치기.py)부터 해요.

---

## 자주 하는 실수와 오류 메시지

| 화면에 나온 것 | 왜 그래요? | 이렇게 고쳐요 |
|---|---|---|
| `ModuleNotFoundError: No module named 'pandas'` | pandas가 없는 파이썬으로 실행했어요 | `python` 대신 `py`로 실행해요. VS Code에서는 인터프리터를 `pythoncore-3.15-64`로 골라요 |
| `FileNotFoundError` | 파이썬이 data 폴더를 못 찾았어요 | 실습 파일의 `dp()`나 문제 파일의 `DATA` 줄을 그대로 써요 |
| `KeyError: 1` (`df[1]`에서) | 대괄호 한 겹은 열 이름을 찾아요 | 줄은 `df.loc[1]` 또는 `df.iloc[1]` (K1) |
| `ValueError: The truth value of a Series is ambiguous...` | 조건 두 개를 `and` / `or`로 엮었어요 | `(조건1) & (조건2)`, `(조건1) \| (조건2)` (K4) |
| `TypeError: unsupported operand type(s) for &` 또는 `Cannot perform 'rand_' ...` | `&`는 썼는데 조건마다 괄호를 안 씌웠어요 | 조건 하나하나를 괄호로 감싸요 (K4) |
| `ValueError: Location based indexing can only have [integer, ...` | `iloc`에 열 이름을 줬어요 | 이름은 `loc`, 번호는 `iloc` (K2) |
| `KeyError: 2` (`loc`에서) | `loc`에 열 번호를 줬어요. "이름이 2인 열"을 찾았어요 | 열 이름을 쓰거나 `iloc`을 써요 (K2) |
| `KeyError: -1` (`loc`에서) | `loc`에 "뒤에서 첫 번째"를 줬어요 | `iloc[-1]` (K2) |
| `KeyError: 0` (거른 표에서) | 거른 표에 이름표 0이 없어요 | 첫 줄은 `iloc[0]`, 또는 `reset_index(drop=True)` (K5) |
| 거른 표에서 `loc[번호]`가 엉뚱한 줄을 줌 (오류 없음) | 그 번호가 이름표로 우연히 있었어요 | 자리는 `iloc` (K5) |
| `IndexError: single positional indexer is out-of-bounds` | 표 크기를 넘는 번호를 `iloc`에 줬어요 | `len(표)`로 줄 수부터 확인해요 (K2) |
| 오류 없이 줄이 하나 더 많음 | `loc[a:b]`는 끝 b를 넣어요 | `iloc`을 쓰거나 `len()`으로 세요 (K2) |
| 나눠 센 합이 전체보다 작음 | 빈 칸은 크기 비교에서 늘 False예요 | `isna().sum()`을 더해 맞춰 봐요 (K3) |
| `~`로 센 것과 반대 조건으로 센 것이 다름 | `~`는 빈 칸을 반대쪽에 넣어요 | 어느 쪽으로 셌는지 밝혀요 (K3) |
| 정렬한 표의 `tail()`이 `nan` | 빈 칸이 맨 뒤로 갔어요 | `max()` · `nlargest()`로 물어요 (K6) |
| `shot.sort_values(...)` 했는데 `shot`이 그대로 | 정렬은 새 표를 돌려줘요 | `rank = shot.sort_values(...)`처럼 담아요 (K6) |
| 다시 돌리면 같은 값끼리 순서가 다름 | 기본 정렬은 같은 값끼리 순서를 약속 안 해요 | `kind="stable"`을 붙여요 (K6) |
| merge 뒤 줄이 줄어듦 (200 → 185) | `how` 기본값 `inner`가 짝 없는 줄을 버렸어요 | `how="left"` 등을 적고 `indicator=True`로 확인 (K7) |
| merge 뒤 줄이 늘어남 (185 → 248) | 오른쪽 표의 키가 겹쳐요 | `len == nunique` 확인, `validate="many_to_one"` (K7) |
| `pandas.errors.MergeError: Merge keys are not unique in right dataset` | `validate`가 키 중복을 잡았어요 | 대장의 겹친 줄 중 맞는 줄을 확인해요 (08단원) |
| merge 뒤 2024가 2024.0으로 찍힘 | 빈 칸이 생겨 정수 열이 소수 열이 됐어요 | `dtype`을 확인하고, 필요하면 `astype("Int64")` (K7) |
| `KeyError: '설비ID'` (merge에서) | 한쪽 표에 그 열 이름이 없어요 | 양쪽 열 이름을 찍어 봐요. 이름이 다르면 `left_on` / `right_on` |
| `형체력_x`, `형체력_y` 열이 생김 | 키가 아닌 열 이름이 양쪽에 겹쳐요 | `suffixes=("_측정", "_기준")` |
| merge가 일부만 붙음 (오류 없음) | 키에 공백·대소문자 차이가 있어요 | `repr()`로 보고 `.str.strip()` · `.str.upper()` (K7) |
| concat 뒤 `loc[0]`이 두 줄 | 이름표가 겹쳤어요 | `ignore_index=True` (K8) |
| concat 뒤 빈 칸이 생김 | 열이 다른 표를 쌓았어요 | 열 이름을 맞추고 빈 칸 수를 세요 (K8) |
| 저장 후 다시 읽으니 `Unnamed: 0` 열 | `to_csv`에서 `index=False`를 빠뜨렸어요 | `to_csv(..., index=False)` (04 K8) |
| `AttributeError: Can only use .str accessor with string values` | 숫자 열에 `.str`을 붙였어요 | `.str`은 글자 열에만 써요 |
| 표의 칸이 삐뚤게 보임 | 한글은 화면에서 2칸 폭이라서예요 | 코드가 틀린 게 아니에요 |

---

## 공부하며 나온 질문 (Q&A)

아직 질문 없음. (공부하다 나온 질문과 답을 여기에 모아요.)

---

## 용어 사전

### 오늘 꼭 알아야 할 말

| 용어 | 쉬운 뜻 | 예시 |
|---|---|---|
| 인덱스 (이름표) | 표 왼쪽에 줄마다 붙은 이름표. 자리 번호가 아니에요 | 거른 표의 `[4, 9, 14, ...]` |
| `loc` | 이름표로 줄·열 고르기. 구간은 **끝 포함** | `df.loc[0:2, "설비"]` → 3줄 |
| `iloc` | 자리 번호(0부터)로 고르기. 구간은 **끝 빠짐** | `df.iloc[-1]` |
| `at` / `iat` | 칸 하나만 꺼내는 전용 도구 (이름표 / 번호) | `small.at[0, "형체력"]` |
| 불리언 Series (마스크) | 줄마다 조건의 답을 적은 True/False 목록 | `df["형체력"] > 300` |
| `&` / `\|` / `~` | 둘 다 / 하나라도 / 뒤집기 (`and` / `or` / `not` 대신) | `(a) & (b)` |
| NaN | 빈 칸 표시. 크기 비교는 늘 False | `nan` |
| `isna()` / `notna()` | 비었니? / 안 비었니? | `s.isna().sum()` |
| `isin([...])` | 목록 안에 있니? (01의 `in`) | `.isin(["불량", "주의"])` |
| `between(a, b)` | a와 b 사이니? (양쪽 끝 포함) | `.between(260, 310)` |
| `reset_index(drop=True)` | 이름표를 0, 1, 2...로 다시 매기기 | 거른 표 정리 |
| `set_index("열")` | 그 열을 이름표로 올리기 | `df.set_index("설비").loc["A"]` |
| `sort_values` | 열 값 기준으로 줄 전체를 세우기 | `.sort_values("형체력", ascending=False)` |
| `ascending` | True = 작은 것부터, False = 큰 것부터 | `ascending=False` |
| `kind="stable"` | 같은 값끼리 원래 순서를 지키는 정렬 | 결과를 남길 정렬에 |
| `nlargest` / `nsmallest` | 큰 것 / 작은 것 N개 바로 뽑기 (빈 칸 빼고) | `shot.nlargest(5, "형체력")` |
| 키 (key) | 두 표를 붙일 때 짝을 맞추는 열 | `설비ID` |
| `merge` | 키로 짝지어 두 표를 옆으로 붙이기 | `pd.merge(a, b, on="설비ID", how="left")` |
| `how` | 어느 쪽 줄을 다 남길지 (inner · left · right · outer). 안 적으면 inner | `how="left"` → 200줄 |
| `indicator=True` | 어디서 온 줄인지 `_merge` 열로 표시 | `both` / `left_only` / `right_only` |
| `concat` | 같은 모양의 표를 위아래로 쌓기 | `pd.concat([a, b], ignore_index=True)` |
| `ignore_index=True` | 쌓을 때 이름표를 0부터 새로 매기기 | `[0, 1, 2, 3]` |
| 로그 / 기준표(대장) | 일이 생길 때마다 쌓이는 표 / 잘 안 바뀌는 고정 정보 표 | `shot` / `master` |

### 나중에 다시 나올 말 (지금은 이름만 알아 둬요)

| 용어 | 쉬운 뜻 | 다시 나오는 곳 |
|---|---|---|
| `groupby` | 설비마다처럼 묶어서 한 번에 계산 (K5에서 `set_index` + `loc["A"]`로 하나씩 한 일) | 06 |
| `sort_index` | 이름표 순서로 다시 세우기 | 06, 07 |
| `copy()` | 원본과 상관없는 새 표 만들기 | 06, 07, 08 |
| `float64` / `int64` / `Int64` | 소수 열 / 정수 열(빈 칸 못 담음) / 빈 칸을 담는 정수 열 | 07 |
| `.str.strip()` | 글자 양쪽 끝 공백 떼기 | 07 |
| `value_counts(dropna=False)` | 빈 칸까지 세기 | 06 |
| `validate` | merge 전에 키 관계 검사 | 이 단원(16번)에서만 써요 |
| `drop_duplicates` | 중복 줄 지우기 | 08 |
| `query` | 조건을 따옴표 안 글자로 적기 | 필요할 때 |
| `join` | 이름표로 붙이는 merge | 필요할 때 |

---

## 더 알고 싶으면 (선택)

여기부터는 안 읽어도 06으로 넘어갈 수 있어요. 궁금할 때 보세요.

### 실습 파일에 나오는 나머지 도구들

| 표현 | 뜻 | 실습 파일 |
|---|---|---|
| `shot.query("형체력 > 300")` | 조건을 따옴표 안에 글자로 적기. **따옴표 안에서는 `and` · `or`** 를 써요 (K4와 반대) | 9, 9-1 |
| `query("형체력 > @limit")` | 밖의 변수는 `@`를 붙여요 | 9-2 |
| `` query("`사이클 타임` < 21") `` | 열 이름에 공백이 있으면 백틱으로 감싸요. 안 그러면 `SyntaxError` | 9-3 |
| `between(20, 21, inclusive="neither")` | 양쪽 끝을 빼고 "사이" (70줄 → 64줄) | 8 |
| `.str.startswith("DIE-A")` · `.str.contains("B-")` | 글자 조건 (~로 시작하니 / ~를 포함하니) | 8-2 |
| `.str.split("-").str[1]` | 글자를 `-`로 잘라 1번 조각 꺼내기 (`DIE-A-01` → `A`) | 8-2 |
| `sort_values(..., na_position="first")` | 빈 칸을 맨 앞으로 | 11 |
| `nlargest(5, "형체력", keep="all")` | 경계에 걸린 동점을 다 넣기 | 12-2 |
| `left_on="설비ID", right_on="장비코드"` | 양쪽 키 열 이름이 다를 때. 키 열이 두 개 남아서 `drop(columns=[...])`로 하나를 지워요 | 17 |
| `suffixes=("_측정", "_기준")` | 겹치는 열 이름에 붙일 꼬리표. 기본값 `_x`, `_y`는 뜻이 없어요 | 17-1 |
| `pd.concat([a, b], axis=1)` | 좌우로 붙이기. 이름표로 짝을 맞춰요 | 19-2 |
| `small.join(대장, on="설비ID")` | 이름표로 붙이는 merge. 기본이 left처럼 동작해서 `merge(..., how="left")`와 같은 결과(`True`)예요 | 19-3 |

### pandas 3에서 달라진 것 하나

실습 파일 6-3번에 적혀 있어요. pandas 3은 "고칠 때 복사한다(Copy-on-Write)" 방식이라, 거른 표를 고쳐도 원본은 안 바뀌고 경고도 안 나요. 옛 자료에 "`copy()`를 안 쓰면 경고(SettingWithCopyWarning)가 난다"고 나와도 지금 이 컴퓨터(pandas 3.1.1)에서는 안 나요. 이번에 실습 파일을 돌렸을 때도 경고 없이 원본 형체력이 `[363.0, 352.0, 361.0]` 그대로였어요. 그래도 실습 파일처럼 `.copy()`를 붙여 두면 "따로 쓰는 표"라는 뜻이 코드에 남아요.

### 참고 자료

1. **pandas 공식 사용자 가이드 - Indexing and selecting data (영어)**
   https://pandas.pydata.org/docs/user_guide/indexing.html
   K1~K4. "보통 파이썬 자르기와 달리 시작과 끝이 **둘 다** 들어간다"(Note that contrary to usual Python slices, both the start and the stop are included)는 문장(함정 ①), `.iloc`은 "주로 정수 자리(0부터 길이-1까지) 기준"이라는 설명, `df['A'] > 2 & df['B'] < 3`이 `df['A'] > (2 & df['B']) < 3`으로 읽히니 괄호로 묶으라는 예(함정 ③)가 있어요.

2. **pandas 공식 문서 - `pandas.merge` (영어)**
   https://pandas.pydata.org/docs/reference/api/pandas.merge.html
   K7. `how` 기본값 `'inner'`, `indicator`의 `_merge` 열과 `left_only` · `right_only` · `both`, `validate`의 `"many_to_one"` = "오른쪽 키가 하나씩인지 검사", `suffixes` 기본값 `("_x", "_y")`가 적혀 있어요. 이 단원에서 안 쓴 `how` 값(`cross`, `left_anti` 등)도 있어요.

3. **pandas 공식 문서 - `DataFrame.sort_values` (영어)**
   https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.sort_values.html
   K6. `kind` 기본값이 `'quicksort'`이고, 같은 값끼리 순서를 지키는 건 `'mergesort'`와 `'stable'`뿐이라고 적혀 있어요. `na_position` 기본값 `'last'`도 있어요 (함정 ④).

4. **pandas 공식 문서 - `pandas.concat` (영어)**
   https://pandas.pydata.org/docs/reference/api/pandas.concat.html
   K8. `ignore_index=True`면 쌓는 방향의 이름표를 쓰지 않고 0, …, n-1로 매긴다는 설명, `axis` 기본값 0(위아래)이 있어요.

5. **파이썬 공식 문서 - Sorting Techniques (영어)**
   https://docs.python.org/3/howto/sorting.html
   K6. "Sorts are guaranteed to be stable"(정렬은 안정적이라고 보장된다. 같은 키를 가진 것들은 원래 순서가 지켜진다)는 문장이 있어요. 01의 `sorted`와 pandas `kind="stable"`이 같은 성질이라는 근거예요.

6. **pandas 공식 사용자 가이드 - Merge, join, concatenate and compare (영어)**
   https://pandas.pydata.org/docs/user_guide/merging.html
   K7·K8. `concat` · `merge` · `join`을 그림과 함께 비교해요. 표가 어떻게 붙는지 그림으로 보고 싶을 때 좋아요.

> 확인 범위: 위 6개 링크는 이번에 가이드를 고쳐 쓰면서 모두 직접 열어 봤어요 (pandas 3.1 문서, 파이썬 3 문서). 각 줄에 적은 내용이 그 페이지에 있는 것까지 확인했어요. 6번은 그림 파일 이름이 페이지에 적혀 있는 것까지만 봤고, 그림이 실제로 뜨는지는 확인하지 않았어요. 전부 영어이고, 한국어 공식 번역은 찾아보지 않았어요. 이전 가이드에 있던 DataCamp `loc vs iloc` 튜토리얼 링크는 이번에 열어 보지 않아서 뺐어요.

---

## 다음 단원 미리보기

06(그룹집계와 상관관계)은 K5에서 본 장면에서 시작해요. `small.set_index("설비ID").loc["DIE-A-01", "형체력"].mean()`처럼 설비 **하나씩** 손으로 평균 낸 일을 `groupby`로 **설비 전부를 한 번에** 해요. 오늘 배운 `merge`도 06의 25번 섹션에서 그대로 다시 써요.
