"""
0-1 BFS.
- 간선 가중치가 0 또는 1인 그래프에서 최단거리
- deque를 이용해 가중치 0은 앞(appendleft), 1은 뒤(append)에 삽입
- 다익스트라(O(E log V)) 대신 O(V + E)로 처리 가능

다익스트라와의 관계:
    - 목적은 같다: 단일 출발 최단거리
    - 다익스트라는 heapq로 "가장 짧은 거리" 노드를 꺼냄 → O((V+E) log V)
    - 0-1 BFS는 deque 앞/뒤 삽입으로 동일한 순서를 보장 → O(V+E)
    - 가중치가 0 또는 1로 제한될 때만 사용 가능 (그 외엔 다익스트라)

deque가 항상 정렬된 상태를 유지하는 이유:
    - 가중치 0 → 현재 거리와 동일 → 앞에 삽입해도 순서 유지
    - 가중치 1 → 현재 거리 + 1   → 뒤에 삽입해도 순서 유지
    - 결과적으로 deque는 항상 [거리 d인 노드들 ... 거리 d+1인 노드들] 형태
    - heapq 없이 우선순위 큐와 동일한 효과
"""

from collections import deque
from typing import List


def bfs_01(start: int, graph: List[List[tuple[int, int]]]) -> List[int]:
    """0-1 BFS 최단거리.

    핵심 패턴:
        가중치 0 → deque 앞에 삽입 (appendleft) → 현재 레벨 유지
        가중치 1 → deque 뒤에 삽입 (append)     → 다음 레벨로 이동
    """
    # start  : 시작 노드
    # graph  : 인접 리스트. graph[u] = [(v, w), ...] (w는 0 또는 1)
    # return : dist[i] = start에서 i까지 최단 거리 (미방문은 INF)

    INF = float("inf")
    dist = [INF] * len(graph)
    dist[start] = 0               # 시작 노드 거리 0으로 초기화
    dq = deque([start])           # deque에 시작 노드 삽입

    while dq:
        cur = dq.popleft()        # 항상 현재 최단거리 노드부터 꺼냄 (deque가 정렬 보장)
        for nxt, w in graph[cur]:
            new_dist = dist[cur] + w
            if new_dist < dist[nxt]:          # 더 짧은 경로 발견 시 갱신
                dist[nxt] = new_dist
                if w == 0:
                    dq.appendleft(nxt)        # 가중치 0: 거리 그대로 → 앞에 삽입 (즉시 처리)
                else:
                    dq.append(nxt)            # 가중치 1: 거리 +1 → 뒤에 삽입 (다음 레벨 처리)
            # ※ 다익스트라와 달리 "이미 처리된 노드 skip" 분기가 없음
            #   → 재삽입될 수 있지만, 거리 조건(new_dist < dist[nxt])이 동일한 역할

    return dist


if __name__ == "__main__":
    # 그래프 예시 (노드 1~4, 1-indexed)
    # '1' -0- '2' -1- '4'
    # |               /
    # 1               0
    # |               /
    # '3' ------------
    n = 4
    graph = [[] for _ in range(n + 1)]
    edges = [(1, 2, 0), (1, 3, 1), (2, 4, 1), (3, 4, 0)]
    for u, v, w in edges:
        graph[u].append((v, w))
        graph[v].append((u, w))

    print(bfs_01(1, graph))
    # [-1 unused, 0, 0, 1, 1]
    # 1->2: 0, 1->3: 1, 1->4: 0+1=1 또는 1+0=1
