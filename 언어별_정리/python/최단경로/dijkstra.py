"""
다익스트라 (Dijkstra).
- 음수 간선 없는 가중치 그래프에서 단일 출발 최단거리
- heapq(최소 힙)로 현재 최단거리가 가장 작은 노드부터 처리
- 시간복잡도: O((V + E) log V)

적용 조건:
    - 간선 가중치 >= 0
    - 음수 간선 있으면 벨만-포드 사용

0-1 BFS와의 차이:
    - 0-1 BFS: 가중치가 0 또는 1로 제한, deque, O(V+E)
    - 다익스트라: 임의 양수 가중치, heapq, O((V+E) log V)

벨만포드와의 차이:
    벨만포드 ⊃ 다익스트라
    다익스트라는 벨만포드의 특수 케이스입니다. 음수 간선이 없다는 조건을 추가하면, 벨만포드를  최적화한 것이 다익스트라입니다.   
"""

import heapq
from typing import List


def dijkstra(start: int, graph: List[List[tuple[int, int]]]) -> List[int]:
    """단일 출발 다익스트라.

    핵심 패턴:
        heap에 (거리, 노드) 형태로 삽입
        꺼낼 때 dist[cur]보다 크면 이미 처리된 노드 → skip
    """
    # start  : 시작 노드
    # graph  : 인접 리스트. graph[u] = [(v, w), ...] (w >= 0)
    # return : dist[i] = start에서 i까지 최단 거리 (미도달은 INF)

    INF = float("inf")
    dist = [INF] * len(graph)     # 모든 노드 거리를 INF로 초기화
    dist[start] = 0               # 시작 노드는 0
    heap = [(0, start)]           # (거리, 노드) — 거리 기준 최소 힙

    while heap:
        d, cur = heapq.heappop(heap)          # 현재 가장 짧은 거리 노드 꺼냄
        if d > dist[cur]:                     # 힙에 남은 outdated 항목 → skip
            continue                          # (더 짧은 경로로 이미 처리됨)
        for nxt, w in graph[cur]:
            new_dist = dist[cur] + w
            if new_dist < dist[nxt]:          # 더 짧은 경로 발견
                dist[nxt] = new_dist          # 거리 갱신
                heapq.heappush(heap, (new_dist, nxt))  # 힙에 재삽입

    return dist


def dijkstra_with_path(start: int, graph: List[List[tuple[int, int]]]) -> tuple[List[int], List[int]]:
    """최단거리 + 경로 복원.

    핵심 패턴:
        prev[nxt] = cur 로 직전 노드를 기록
        목적지에서 prev를 역추적하면 경로 복원 가능
    """
    # return : (dist 배열, prev 배열)
    #          경로 복원: end에서 prev 역추적 → start까지

    INF = float("inf")
    n = len(graph)
    dist = [INF] * n
    prev = [-1] * n               # prev[i] = i에 도달하기 직전 노드 (-1은 미방문)
    dist[start] = 0
    heap = [(0, start)]

    while heap:
        d, cur = heapq.heappop(heap)
        if d > dist[cur]:
            continue
        for nxt, w in graph[cur]:
            new_dist = dist[cur] + w
            if new_dist < dist[nxt]:
                dist[nxt] = new_dist
                prev[nxt] = cur               # 경로 갱신 시 직전 노드도 함께 기록
                heapq.heappush(heap, (new_dist, nxt))

    return dist, prev


def reconstruct_path(prev: List[int], start: int, end: int) -> List[int]:
    """prev 배열로 start -> end 경로 복원."""
    # prev  : dijkstra_with_path의 prev 배열
    # return: [start, ..., end] 경로. 도달 불가면 []

    path = []
    cur = end
    while cur != -1:              # prev가 -1(시작점 이전)이 될 때까지 역추적
        path.append(cur)
        cur = prev[cur]           # 직전 노드로 이동
    path.reverse()                # 역추적한 결과를 뒤집어 start→end 순서로
    return path if path[0] == start else []  # start에 못 닿으면 도달 불가


if __name__ == "__main__":
    # 그래프 예시 (1-indexed, 노드 1~5)
    #   1 -2- 2 -1- 4
    #   |         /
    #   4        3
    #   |       /
    #   3 --1--
    n = 5
    graph = [[] for _ in range(n + 1)]
    edges = [(1, 2, 2), (1, 3, 4), (2, 3, 1), (2, 4, 1), (3, 4, 3), (4, 5, 1)]
    for u, v, w in edges:
        graph[u].append((v, w))
        graph[v].append((u, w))

    dist = dijkstra(1, graph)
    print(dist)  # [INF, 0, 2, 3, 3, 4]

    dist2, prev = dijkstra_with_path(1, graph)
    print(reconstruct_path(prev, 1, 5))  # [1, 2, 4, 5]
