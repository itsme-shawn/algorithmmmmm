---
category: 정수론
tier: S2
key_idea: 에라토스테네스의 체로 (n, 2n] 소수 개수 카운팅
---

# [BOJ 4948] 베르트랑 공준

(Silver II) <https://www.acmicpc.net/problem/4948>

## 문제 정보

**핵심 요구사항**: n이 주어질 때, n < p ≤ 2n 범위에 속하는 소수의 개수를 구하라

**제약 조건**:
- 0 < n ≤ 123,456
- n = 0이 입력될 때까지 반복

**메타데이터**:
- 난이도: Silver II
- 카테고리: 수학, 정수론, 소수 판정, 에라토스테네스의 체
- **작성일**: 2026-02-28

---

## 사고흐름

1. **첫 인상 → 핵심 추상화 도출**

   "n < p ≤ 2n인 소수 개수"를 구하라는 요구는 결국 **특정 범위의 소수 개수**를 구하는 것이다.

   > **포착 신호**: "범위 내 소수 개수" → 에라토스테네스의 체로 전체 소수를 미리 구해두고, 구간 합으로 처리

   문제는 "2n까지 소수 개수 - n까지 소수 개수"로 바뀐다.

2. **알고리즘 선택 → 에라토스테네스의 체**

   개별 소수 판정(O(√n))을 매 수마다 적용하면 O(n√n)이 되어 느릴 수 있다.
   에라토스테네스의 체로 [2, 2n] 전체를 한 번에 처리하면 O(n log log n)이며, 쿼리가 여러 개여도 한 번의 체 실행으로 해결 가능하다.

3. **특이 조건 처리**

   n = 0 입력 시 종료. `while True` + `break` 패턴으로 처리.
   n이 0~1인 경우: 1은 소수가 아니고, (1, 2] 범위에 소수 2가 있으므로 답 = 1. n = 0이면 입력받지 않으므로 문제 없음.

4. **시간 복잡도 검증**

   n ≤ 123,456 → 2n ≤ 246,912. 쿼리마다 O(n log log n) 체 실행.
   쿼리 수가 많아지면 느려질 수 있어 **사전 계산(precompute)이 더 좋은 전략**이나, 이 코드도 통과 가능한 범위.

---

## 핵심아이디어

**① 핵심 추상화**

"n < p ≤ 2n인 소수 개수"
→ "2n까지 소수 개수(cnt) - n까지 소수 개수(save)"로 변환

**② 정당성 근거**

소수 개수를 누적 카운팅하는 도중 `i == n` 시점에 cnt를 저장(save)한다.
이후 2n까지 체를 모두 돌고 나면 cnt - save가 (n, 2n] 범위의 소수 개수가 된다.
별도의 prefix 배열 없이 **단일 루프 내에서 스냅샷을 찍는** 방식으로 구현.

**③ 구현 포인트**

- `check[i] == 0`이면 소수 → cnt 증가 후 배수 마킹
- 마킹 시작이 `i`부터 (자기 자신도 합성수로 마킹됨) → 이후 `check[i]`는 1이지만 cnt는 이미 증가했으므로 무결
- `if i == n: save = cnt` 로 구간 경계값 기록

---

## 풀이

### 풀이 1 (내 코드)

```python
import sys

read = sys.stdin.readline

while True:
    n = int(read())
    if n == 0:
        break
    cnt = 0
    save = 0
    check = [0] * (2 * n + 1)
    for i in range(2, 2 * n + 1):
        if check[i] == 0:
            cnt += 1
            for j in range(i, 2 * n + 1, i):
                check[j] = 1
        if i == n:
            save = cnt
    print(cnt - save)
```

#### 핵심 포인트
- `save = cnt` (i == n 시점): prefix 배열 없이 구간 경계를 스냅샷으로 처리
- `check[j] = 1` 마킹이 j = i부터 시작 — 자기 자신도 마킹하지만, 이미 cnt를 증가시킨 뒤이므로 정확

#### 로직 설명

**에라토스테네스의 체 + 구간 카운팅**

```python
for i in range(2, 2 * n + 1):
    if check[i] == 0:
        cnt += 1               # 소수 발견
        for j in range(i, 2 * n + 1, i):
            check[j] = 1      # 배수 전부 마킹
    if i == n:
        save = cnt             # n까지의 소수 개수 저장
```

**입력 예시 n = 10으로 데이터 흐름 추적**:
```
범위: (10, 20]의 소수 개수 구하기

i=2: 소수, cnt=1, 마킹: 2,4,6,8,10,12,14,16,18,20
i=3: 소수, cnt=2, 마킹: 3,6,9,12,15,18
i=4: check[4]=1, skip
i=5: 소수, cnt=3, 마킹: 5,10,15,20
i=6: skip
i=7: 소수, cnt=4, 마킹: 7,14
i=8,9,10: skip
i=10(==n): save = 4  ← 스냅샷
i=11: 소수, cnt=5 (11은 소수)
i=13: 소수, cnt=6
i=17: 소수, cnt=7
i=19: 소수, cnt=8
...끝

cnt - save = 8 - 4 = 4
정답: 11, 13, 17, 19 → 4개 ✓
```

#### 장단점
- **장점**: 구현 단순, prefix 배열 불필요, 직관적인 스냅샷 방식
- **단점**: 쿼리마다 새 체를 생성 → 여러 쿼리 입력 시 반복 계산으로 비효율

---

### 풀이 1.1 (AI 첨삭)

```python
import sys

read = sys.stdin.readline

while True:
    n = int(read())
    if n == 0:
        break
    cnt = 0
    save = 0
    check = [0] * (2 * n + 1)
    for i in range(2, 2 * n + 1):
        if check[i] == 0:
            cnt += 1
            for j in range(i, 2 * n + 1, i):
# 💡 [코멘트]: j를 i부터 시작하면 소수 i 자신도 check[i]=1로 마킹됨. i*i부터 시작해도 결과 동일하고 더 빠름
# ✅ [추천]: for j in range(i * i, 2 * n + 1, i): (단, i*i > 2*n이면 루프 안 돎)
                check[j] = 1
        if i == n:
            save = cnt
    print(cnt - save)
# 💡 [코멘트]: 쿼리마다 [0, 2n] 체를 새로 생성 — n이 클수록, 쿼리가 많을수록 비효율
# ✅ [추천]: while 루프 밖에서 MAX=246913으로 체 1회 계산 후 prefix 합산 사용 (풀이 2 참고)
```

#### 리뷰 요약 테이블

| 위치 | 코멘트 | 분류 |
|------|--------|------|
| `for j in range(i, ...)` | i부터 마킹하면 소수 자신이 마킹됨. i*i부터 시작하면 불필요한 마킹 제거 | 💬 개선 |
| `check = [0] * (2*n+1)` (루프 내) | 쿼리마다 체 재생성 — 입력이 많을수록 중복 계산 증가 | 💬 개선 |

---

### 풀이 2 (AI 모범답안 — 사전 계산)

```python
import sys
input = sys.stdin.readline

MAX = 123456 * 2 + 2  # 246914

# 1회 체 계산
is_prime = [True] * MAX
is_prime[0] = is_prime[1] = False
for i in range(2, int(MAX**0.5) + 1):
    if is_prime[i]:
        for j in range(i * i, MAX, i):
            is_prime[j] = False

# prefix 소수 개수 배열
prefix = [0] * MAX
for i in range(1, MAX):
    prefix[i] = prefix[i - 1] + (1 if is_prime[i] else 0)

while True:
    n = int(input())
    if n == 0:
        break
    print(prefix[2 * n] - prefix[n])
```

**차이점**:
- 체와 prefix 배열을 쿼리와 무관하게 **1회만** 계산
- 각 쿼리는 O(1) (`prefix[2n] - prefix[n]`)
- 쿼리 수가 많을수록 압도적으로 유리

---

## 디버깅 기록

- `check[j] = 1`에서 j가 i부터 시작하는 점 — 소수 자체가 합성수로 마킹되지만 이미 cnt를 올린 뒤라서 정확. 헷갈릴 수 있는 부분이나 버그는 아님.
- n=1 엣지케이스: (1, 2] → 소수 2 하나 → 정답 1. 체에서 i=2일 때 cnt=1, i==n(1)은 루프 시작 전에 통과하므로 save=0, cnt-save=1 → 맞음.

---

## 비슷한 문제에서의 사고과정

**패턴 일반화**:
- "구간 [a, b]의 소수 개수" → 에라토스테네스의 체 + prefix 합산
- "여러 쿼리에 같은 체 재사용" → 사전 최대값으로 1회 계산 후 배열 공유

**자주 하는 실수**:
- 범위를 `n+1 ~ 2n`이 아닌 `n ~ 2n`으로 설정 (n 자체 포함 여부)
- 쿼리마다 체를 재생성 — 테스트케이스가 많으면 시간 초과 가능

**관련 문제**:
- [1929. 소수 구하기](https://www.acmicpc.net/problem/1929) (Silver III) — 구간 소수 열거
- [6588. 골드바흐의 추측](https://www.acmicpc.net/problem/6588) (Silver I) — 소수 체 + 구간 탐색

---

## 정리 요약

2n까지 에라토스테네스의 체를 돌리면서 i == n 시점에 cnt를 스냅샷(save)으로 기록한 뒤, 최종 cnt - save로 (n, 2n] 구간의 소수 개수를 구한다. 단일 루프에서 구간 경계를 스냅샷으로 처리하는 깔끔한 아이디어이나, 다수 쿼리 대응을 위해서는 사전 계산 + prefix 배열 방식이 더 효율적이다.

**핵심 키워드**: 에라토스테네스의 체, 소수 구간 카운팅, prefix 합, 사전 계산
