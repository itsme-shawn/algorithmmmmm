# Programmers 17680 — [1차] 캐시

(Lv. 2) <https://school.programmers.co.kr/learn/courses/30/lessons/17680>

## 문제 정보

**핵심 요구사항**: LRU 캐시 교체 알고리즘을 구현하여 도시 목록 처리 시 총 실행시간 반환

**제약 조건**:
- 0 ≤ cacheSize ≤ 30
- 최대 도시 수: 100,000개
- 도시 이름: 영문자만, 대소문자 구분 없음, 최대 20자
- cache hit: 실행시간 1 / cache miss: 실행시간 5

**메타데이터**:
- 난이도: 🟠 Lv. 2 (중급)
- 카테고리: 2018 KAKAO BLIND RECRUITMENT
- **작성일**: 2026-02-24

---

## 사고흐름

1. **첫 인상**: LRU를 직접 구현 → 리스트로 순서를 관리, 가장 오래된 것(앞)을 제거
2. **자료구조/알고리즘 선택**: 리스트(deque처럼 활용) + 선형 탐색
   - 선택 근거: cacheSize ≤ 30으로 매우 작아 O(n) 탐색도 무방
3. **특이 조건 처리**:
   - `cacheSize = 0`: 캐시가 없으므로 항상 miss, append 하지 않아야 함
   - 대소문자 무시: `city.upper()` 로 정규화
4. **시간 복잡도 검증**: O(cities × cacheSize) = O(100,000 × 30) = 3M → 충분

---

## 핵심아이디어

**LRU는 "가장 최근에 사용된 것을 리스트 끝에" 유지하는 방식으로 구현한다. cache miss면 앞에서 제거(popleft) 후 뒤에 추가, cache hit이면 해당 위치에서 꺼내 뒤로 이동시킨다. cacheSize = 0 예외 처리에 주의.**

---

## 풀이

### 풀이 1 (내 코드)

```python
def solution(cacheSize, cities):
    answer = 0
    cache = []

    for city in cities:
        city = city.upper()
        if city not in cache:
            answer += 5
            if cache and len(cache) >= cacheSize:
                cache.pop(0)
            if cacheSize > 0:
                cache.append(city)
        else:
            answer += 1
            if len(cache) >= 2:
                idx = cache.index(city)
                cache = cache[:idx] + cache[idx+1:] + [city]

    return answer
```

#### 핵심 포인트
- cache miss 시 `cacheSize > 0` 조건으로 cacheSize=0 예외 처리
- cache hit 시 해당 원소를 빼내고 맨 뒤로 이동 (LRU 갱신)

#### 로직 설명

**LRU 갱신 (cache hit)**

```python
idx = cache.index(city)
cache = cache[:idx] + cache[idx+1:] + [city]
```

- 해당 도시를 중간에서 제거하고 맨 뒤(최근 사용)로 이동
- `len(cache) >= 2` 조건: 원소가 1개면 이동 불필요

**입력 예시로 데이터 흐름 추적 (case 2: cacheSize=3)**:
```
cities = [Jeju, Pangyo, Seoul, Jeju, Pangyo, Seoul, Jeju, Pangyo, Seoul]

Jeju   → miss(5) cache=[JEJU]
Pangyo → miss(5) cache=[JEJU, PANGYO]
Seoul  → miss(5) cache=[JEJU, PANGYO, SEOUL]
Jeju   → hit (1) cache=[PANGYO, SEOUL, JEJU]
Pangyo → hit (1) cache=[SEOUL, JEJU, PANGYO]
Seoul  → hit (1) cache=[JEJU, PANGYO, SEOUL]
Jeju   → hit (1) cache=[PANGYO, SEOUL, JEJU]
Pangyo → hit (1) cache=[SEOUL, JEJU, PANGYO]
Seoul  → hit (1) cache=[JEJU, PANGYO, SEOUL]

총 5+5+5+1+1+1+1+1+1 = 21
```

#### 장단점
- **장점**: cacheSize가 최대 30으로 매우 작아 리스트 슬라이싱도 충분히 빠름
- **단점**: cacheSize가 클 경우 `collections.deque` + `OrderedDict` 방식이 더 효율적

### 풀이 2 (AI 모범답안)

#### OrderedDict 사용법 정리

```python
from collections import OrderedDict

od = OrderedDict()

# 1. 삽입 — 넣은 순서대로 유지
od['a'] = 1
od['b'] = 2
od['c'] = 3
# od: [a, b, c]

# 2. in 연산자 — dict와 동일하게 O(1) 키 존재 확인
'a' in od   # True

# 3. del — 특정 키 삭제 O(1)
del od['b']
# od: [a, c]

# 4. move_to_end(key, last=True) — 키를 맨 끝으로 이동 O(1)
od.move_to_end('a')
# od: [c, a]

# move_to_end(key, last=False) 이면 맨 앞으로 이동
od.move_to_end('a', last=False)
# od: [a, c]

# 5. popitem(last=True)  — 마지막(가장 최근) 항목 제거 후 반환 O(1)
od.popitem(last=True)   # ('c', 3)
# od: [a]

# popitem(last=False) — 첫 번째(가장 오래된) 항목 제거 후 반환 O(1)
od.popitem(last=False)  # ('a', 1)
# od: []

# 6. 순서 확인
list(od.keys())    # 삽입 순서대로 키 목록
list(od.values())  # 삽입 순서대로 값 목록
```

> **LRU에서 핵심 패턴**
> - 왼쪽(앞) = 가장 오래된 항목 → `popitem(last=False)` 로 evict
> - 오른쪽(뒤) = 가장 최근 항목 → 새 항목 삽입 or `move_to_end()`

---

#### move_to_end 사용 버전

```python
from collections import OrderedDict

def solution(cacheSize, cities):
    if cacheSize == 0:
        return len(cities) * 5

    cache = OrderedDict()
    answer = 0

    for city in cities:
        city = city.upper()
        if city in cache:
            answer += 1
            cache.move_to_end(city)          # 맨 뒤로 이동 (최근 사용 표시)
        else:
            answer += 5
            cache[city] = True
            if len(cache) > cacheSize:
                cache.popitem(last=False)    # 가장 오래된 항목 제거

    return answer
```

#### move_to_end 없이 구현 (삭제 후 재삽입)

```python
from collections import OrderedDict

def solution(cacheSize, cities):
    if cacheSize == 0:
        return len(cities) * 5

    cache = OrderedDict()
    answer = 0

    for city in cities:
        city = city.upper()
        if city in cache:
            answer += 1
            del cache[city]      # 기존 위치에서 삭제
            cache[city] = True   # 맨 뒤에 재삽입 → 최근 사용 표시
        else:
            answer += 5
            cache[city] = True
            if len(cache) > cacheSize:
                cache.popitem(last=False)

    return answer
```

- `del cache[city]` + `cache[city] = True` 조합이 `move_to_end(city)` 와 동일하게 동작
- `OrderedDict`는 삽입 순서를 기억하므로, 삭제 후 재삽입하면 항상 맨 뒤로 위치
- 두 방법 모두 O(1), 가독성 면에서는 `move_to_end`가 의도를 더 명확히 표현

| 방법 | 코드 | 동작 |
|------|------|------|
| `move_to_end` | `cache.move_to_end(city)` | 내부적으로 삭제 후 재삽입 |
| 직접 구현 | `del cache[city]` → `cache[city] = True` | 명시적으로 삭제 후 재삽입 |

### 풀이 3 (deque + dict)

#### 구조

```
dict  → O(1) hit/miss 확인  (key: 도시명, value: True)
deque → LRU 순서 유지       (왼쪽=오래된, 오른쪽=최근)
```

```python
from collections import deque

def solution(cacheSize, cities):
    if cacheSize == 0:
        return len(cities) * 5

    cache_deque = deque()   # 순서 관리
    cache_dict  = {}        # O(1) 존재 확인

    answer = 0

    for city in cities:
        city = city.upper()
        if city in cache_dict:                  # hit: O(1)
            answer += 1
            cache_deque.remove(city)            # 중간 제거: O(cacheSize)
            cache_deque.append(city)            # 맨 뒤로 재삽입
        else:                                   # miss
            answer += 5
            if len(cache_deque) >= cacheSize:
                evicted = cache_deque.popleft() # 가장 오래된 항목 제거: O(1)
                del cache_dict[evicted]
            cache_deque.append(city)
            cache_dict[city] = True

    return answer
```

#### 각 연산 복잡도 비교

| 연산 | list (풀이1) | deque+dict (풀이3) | OrderedDict (풀이2) |
|------|-------------|-------------------|---------------------|
| hit 확인 | O(n) `in list` | **O(1)** `in dict` | **O(1)** `in dict` |
| hit 시 순서 갱신 | O(n) 슬라이싱 | O(n) `deque.remove` | **O(1)** `move_to_end` |
| miss 시 evict | O(n) `pop(0)` | **O(1)** `popleft` | **O(1)** `popitem` |
| miss 시 삽입 | O(1) `append` | O(1) `append` | O(1) `dict[key]` |

> `deque + dict`는 hit 확인을 O(1)로 개선하지만, **hit 시 순서 갱신은 여전히 O(n)**
> 완전한 O(1) LRU는 내부적으로 이중 연결 리스트를 쓰는 `OrderedDict`만 가능

#### 데이터 흐름 추적 (cacheSize=3)

```
Jeju   → miss  cache_deque=[JEJU]              cache_dict={JEJU}
Pangyo → miss  cache_deque=[JEJU, PANGYO]      cache_dict={JEJU, PANGYO}
Seoul  → miss  cache_deque=[JEJU, PANGYO, SEOUL]
Jeju   → hit   remove(JEJU) → append(JEJU)
               cache_deque=[PANGYO, SEOUL, JEJU]
NewYork→ miss  popleft() → PANGYO evict
               cache_deque=[SEOUL, JEJU, NEWYORK]
```

---

## 비슷한 문제에서의 사고과정

**패턴 일반화**:
- 캐시/큐에서 "순서 유지 + 특정 원소 이동" 패턴 → `OrderedDict` 또는 deque + dict 조합
- 크기 제한이 있는 자료구조 관리: 초과 시 가장 오래된 것 제거

**자주 하는 실수/오해 포인트**:
- `cacheSize = 0` 예외: 캐시에 아무것도 넣으면 안 됨 → 모두 miss
- 대소문자 정규화 누락: `"Jeju"`와 `"jeju"`를 다른 도시로 처리하는 실수
- cache hit 시 LRU 갱신(순서 변경)을 빠뜨리면 잘못된 eviction 발생

---

## 정리 요약

LRU 캐시를 리스트로 직접 시뮬레이션하는 구현 문제. cacheSize가 최대 30으로 작아 O(n) 탐색도 통과되며, 핵심은 hit 시 해당 원소를 맨 뒤로 이동시키는 LRU 갱신 로직과 cacheSize=0 예외 처리다. 실무 수준의 구현에서는 `OrderedDict`를 활용하면 O(1) 갱신이 가능하다.

**핵심 키워드**: LRU, 캐시 교체 알고리즘, OrderedDict, 시뮬레이션
