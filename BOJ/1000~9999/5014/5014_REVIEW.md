---
category: 그래프/최단거리
tier: S1
key_idea: 1차원 BFS, 층간 이동 최단횟수
---

# BOJ 5014 — 스타트링크

https://www.acmicpc.net/problem/5014

## 문제 정보

**핵심 요구사항**: F층 건물에서 S층 → G층까지 엘리베이터로 이동할 때 최소 버튼 횟수 출력. 불가능하면 "use the stairs"

**제약 조건**:
- 1 ≤ F ≤ 1,000,000
- 1 ≤ S, G ≤ F
- 0 ≤ U, D ≤ F

**메타데이터**:
- 티어: Silver I
- 태그: BFS, 그래프 탐색
- 해결자 수: 18,308명 | 평균 시도: 2.9회

---

## 사고흐름

1. **첫 인상**: 각 층을 노드, 버튼 1번을 간선으로 보면 최단 경로 문제
2. **자료구조/알고리즘 선택**: BFS — 모든 이동 비용이 1로 동일하므로 BFS가 최소 횟수를 보장
3. **특이 조건 처리**: `D=0`이면 `-D`가 0이 되어 현재 층을 큐에 다시 넣는 무한루프 위험 → `offset and ...` 조건으로 차단
4. **시간 복잡도 검증**: 각 층을 최대 1번씩 방문 → O(F), F ≤ 1,000,000이라 충분

---

## 핵심아이디어

**각 층을 노드, U/D 버튼을 간선으로 취급하는 BFS 최단경로**

버튼 1번 = 이동 비용 1로 동일하므로 BFS로 탐색하면 처음 G층에 도달한 순간의 깊이가 최솟값이 된다.

---

## 풀이

### 풀이 1 (내 코드)

```python
from collections import deque

import sys
read = sys.stdin.readline

F,S,G,U,D = map(int ,read().split())

q = deque([(S,0)])
flag = False
cache = dict()

while q:
    cur, L = q.popleft()

    if cur == G:
        print(L)
        flag = True
        break
    elif cur < 1 or cur > F:
        continue

    for offset in [U,-D]:
        nxt = cur + offset
        if offset and 0 < nxt <= F and nxt not in cache:
            cache[nxt] = True
            q.append((nxt, L+1))

if not flag:
    print("use the stairs")
```

#### 핵심 포인트
- `if offset and ...`: U 또는 D가 0일 때 현재 층 재삽입을 방지
- 범위 체크(`cur < 1 or cur > F`)를 dequeue 후에 하는 방식 — 큐에 넣기 전 필터링하는 방식과 동일한 결과

#### 로직 설명

**visited를 dict로 관리**

```python
cache = dict()
...
if offset and 0 < nxt <= F and nxt not in cache:
    cache[nxt] = True
    q.append((nxt, L+1))
```

방문 여부를 dict의 key 존재 여부로 확인한다. 큐에 넣는 시점에 바로 표시해 중복 삽입을 막는다.

**입력 예시로 데이터 흐름 추적**:
```
입력: F=10, S=1, G=10, U=2, D=1

초기: q=[(1,0)], cache={}

1층 처리: cur=1, L=0
  → nxt=3 (1+2), cache={3}, q=[(3,1)]
  → nxt=0 (1-1), 범위 밖 → 스킵

3층 처리: cur=3, L=1
  → nxt=5, cache={3,5}, q=[(5,2)]
  → nxt=2, cache={3,5,2}, q=[(5,2),(2,2)]
...
10층 도달 → print(최솟값)
```

#### 장단점
- **장점**: 이동 후 범위 체크를 dequeue 시점에 하므로 코드가 간결
- **단점**: dict는 list/배열 visited보다 메모리·접근 비용이 약간 높음

### 풀이 2 (모범답안)

```python
from collections import deque
import sys
input = sys.stdin.readline

F, S, G, U, D = map(int, input().split())

visited = [False] * (F + 1)
visited[S] = True
q = deque([(S, 0)])
ans = -1

while q:
    cur, dist = q.popleft()
    if cur == G:
        ans = dist
        break
    for nxt in [cur + U, cur - D]:
        if 1 <= nxt <= F and not visited[nxt]:
            visited[nxt] = True
            q.append((nxt, dist + 1))

print(ans if ans != -1 else "use the stairs")
```

- `visited` 배열(O(1) 인덱스 접근)로 방문 처리 — dict보다 빠름
- 시작 층 `S`를 미리 visited 처리해 D=0 엣지 케이스도 자연스럽게 처리
- `flag` 없이 `ans` 변수 하나로 결과 관리

---

## 비슷한 문제에서의 사고과정

**패턴 일반화**:
- 이동 비용이 모두 1로 동일한 최단경로 → BFS
- "층/칸 이동" 문제는 각 위치를 노드로 보고 가능한 이동을 간선으로 모델링

**자주 하는 실수/오해 포인트**:
- U 또는 D가 0일 때 처리 누락 → 무한루프 발생
- visited 표시를 dequeue 시점에 하면 중복 삽입으로 TLE 가능 → 큐에 넣을 때 바로 표시

**관련 문제 목록**:
- [2606. 바이러스](https://www.acmicpc.net/problem/2606) (Silver III) — BFS 컴포넌트 카운트
- [1697. 숨바꼭질](https://www.acmicpc.net/problem/1697) (Silver I) — 1차원 BFS, 유사 구조

---

## 코드 리뷰 (Java — 5014_3.java)

> 원본 코드를 유지하면서 `💡 [리뷰]` 마커로 첨삭. 나중에 부족한 부분을 다시 확인하기 위한 기록.

```java
static int solution(int F, int S, int G, int U, int D) {
    boolean[] visited = new boolean[F + 1];

    // 💡 [리뷰] LinkedList는 노드 객체를 매번 할당해 GC 부담이 있음.
    //        BFS 큐는 ArrayDeque가 약 2배 빠름 (배열 기반, 노드 할당 없음)
    //        ✅ 대안: Deque<int[]> queue = new ArrayDeque<>();
    Queue<int[]> queue = new LinkedList<>();
    visited[S] = true;
    queue.offer(new int[]{S, 0});

    while (!queue.isEmpty()) {
        int[] cur = queue.poll();
        int floor = cur[0];
        int dist  = cur[1];

        if (floor == G) {
            return dist;
        }

        int[] nexts = {floor + U, floor - D};

        for (int next : nexts) {
            if (1 <= next && next <= F && !visited[next]) {
                visited[next] = true;
                queue.offer(new int[]{next, dist+1}); // 💡 [리뷰] dist + 1 (스페이싱 통일 권장)
            }
        }
    }

    return -1;
}
// 💡 [리뷰] 대안 구조: dist[] 배열로 거리 관리 시 큐 원소를 Integer 하나로 줄일 수 있음
//        → int[] 쌍 할당 오버헤드 제거, 코드도 간결해짐
//   int[] dist = new int[F + 1]; Arrays.fill(dist, -1); dist[S] = 0;
//   Queue<Integer> queue = new ArrayDeque<>();
//   queue.offer(S);
//   while (!queue.isEmpty()) {
//       int floor = queue.poll();
//       if (floor == G) return dist[floor];
//       for (int next : new int[]{floor + U, floor - D}) {
//           if (1 <= next && next <= F && dist[next] == -1) {
//               dist[next] = dist[floor] + 1;
//               queue.offer(next);
//           }
//       }
//   }
//   return -1;
```

### 리뷰 요약

| 위치 | 내용 |
|------|------|
| 큐 선언 | `LinkedList` → `ArrayDeque` 권장. BFS에서 약 2배 빠름 |
| `dist+1` | `dist + 1`로 스페이싱 통일 (사소하지만 일관성) |
| 함수 끝 | `dist[]` 배열 방식으로 큐 원소를 `Integer` 하나로 단순화 가능 |

---

## 정리 요약

엘리베이터 이동을 그래프 BFS로 모델링하는 문제. 각 버튼 클릭을 비용 1의 간선으로 보고 BFS로 최단 거리를 구한다. U 또는 D가 0인 경우를 visited 처리로 방어하는 것이 핵심.

**핵심 키워드**: BFS, 1차원 최단경로, visited 처리 시점

**작성일**: 2026-02-24
