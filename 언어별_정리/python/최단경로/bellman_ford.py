"""
벨만-포드 (Bellman-Ford).
- 음수 간선이 있는 그래프에서 단일 출발 최단거리
- 시간복잡도: O(VE) → 다익스트라보다 느리므로 음수 간선 있을 때만 사용
- 음수 사이클 감지 가능 (V번째 릴렉세이션에서도 갱신되면 음수 사이클 존재)

다익스트라와 차이:
    - 다익스트라: 음수 간선 불가, O((V+E) log V)
    - 벨만-포드: 음수 간선 허용, 음수 사이클 감지 가능, O(VE)

핵심 패턴:
    V-1번 모든 간선을 순회하며 릴렉세이션(거리 갱신)
    V번째에도 갱신되면 음수 사이클 존재
"""

from typing import List, Optional


def bellman_ford(
    start: int,
    n: int,
    edges: List[tuple[int, int, int]]
) -> Optional[List[int]]:
    """벨만-포드 최단거리.

    핵심 패턴:
        dist[start] = 0 으로 초기화
        V-1번 반복: 모든 간선 (u, v, w)에 대해
            dist[v] > dist[u] + w 이면 갱신
        V번째 반복에서도 갱신되면 음수 사이클 → None 반환
    """
    # start  : 시작 노드 (1-indexed)
    # n      : 노드 수
    # edges  : (u, v, w) 방향 간선 목록 (w는 음수 가능)
    # return : dist 배열. 음수 사이클 존재하면 None

    INF = float("inf")
    dist = [INF] * (n + 1)
    dist[start] = 0               # 시작 노드만 0, 나머지는 INF

    for i in range(n):            # 총 V번 반복 (V-1번 릴렉세이션 + 1번 사이클 감지)
        updated = False
        for u, v, w in edges:
            if dist[u] != INF and dist[u] + w < dist[v]:  # dist[u]==INF면 skip (아직 미도달 노드)
                dist[v] = dist[u] + w                     # 릴렉세이션: 더 짧은 경로로 갱신
                updated = True
        if not updated:           # 이번 라운드에서 갱신 없음 → 이미 최단거리 확정, 조기 종료
            break
        if i == n - 1:            # V번째(마지막) 라운드에서도 갱신됐다면 음수 사이클 존재
            return None           # 음수 사이클이 있으면 최단거리가 -∞로 발산하므로 None 반환

    return dist


if __name__ == "__main__":
    # 일반 케이스 (음수 간선 있지만 음수 사이클 없음)
    n = 4
    edges = [(1, 2, 4), (1, 3, 3), (2, 4, 2), (3, 2, -2), (3, 4, 5)]
    # 1->3->2->4: 3 + (-2) + 2 = 3 이 1->2->4: 4+2=6 보다 짧음
    print(bellman_ford(1, n, edges))  # [INF, 0, 1, 3, 3]

    # 음수 사이클 감지
    edges_cycle = [(1, 2, 1), (2, 3, -1), (3, 1, -1)]
    print(bellman_ford(1, 3, edges_cycle))  # None
