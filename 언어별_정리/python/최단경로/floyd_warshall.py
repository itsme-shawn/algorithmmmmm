"""
플로이드-워셜 (Floyd-Warshall).
- 모든 쌍(all-pairs) 최단거리
- 시간복잡도: O(V^3) → 노드 수가 적을 때(~500) 사용
- 음수 간선 허용. 음수 사이클 감지 가능 (dist[i][i] < 0 이면 사이클)

다익스트라와 차이:
    - 다익스트라: 단일 출발, O((V+E) log V), 모든 쌍이면 V번 실행 O(V(V+E) log V)
    - 플로이드: 모든 쌍, O(V^3), 코드 단순, 음수 간선 허용

핵심 패턴 (3중 for문):
    for k in range(1, n+1):          # 경유 노드
        for i in range(1, n+1):      # 출발 노드
            for j in range(1, n+1):  # 도착 노드
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
"""

from typing import List


def floyd_warshall(n: int, edges: List[tuple[int, int, int]]) -> List[List[int]]:
    """모든 쌍 최단거리.

    핵심 패턴:
        초기화: dist[i][i]=0, 간선은 dist[u][v]=w, 나머지는 INF
        3중 for문으로 경유 노드 k를 거치는 경로와 비교하며 갱신
    """
    # n      : 노드 수 (1-indexed)
    # edges  : (u, v, w) 방향 간선 목록 (w는 음수 가능)
    # return : dist[i][j] = i에서 j까지 최단 거리 (미도달은 INF)
    #          dist[i][i] < 0 이면 음수 사이클 존재

    INF = float("inf")
    dist = [[INF] * (n + 1) for _ in range(n + 1)]  # dist[i][j] = i→j 최단거리
    for i in range(n + 1):
        dist[i][i] = 0                # 자기 자신까지의 거리는 0
    for u, v, w in edges:
        dist[u][v] = min(dist[u][v], w)  # 중복 간선이 있을 경우 더 짧은 값 유지

    # 핵심: k를 경유하는 경로가 기존 경로보다 짧으면 갱신
    # "i → k → j" vs "i → j (직접)"
    # ※ k(경유 노드)가 가장 바깥 루프여야 정확한 결과 보장
    for k in range(1, n + 1):           # 경유 노드 (1~n을 순서대로 허용)
        for i in range(1, n + 1):       # 출발 노드
            if dist[i][k] == INF:       # i→k가 INF면 어차피 갱신 불가 → skip
                continue
            for j in range(1, n + 1):   # 도착 노드
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    return dist


def has_negative_cycle(dist: List[List[int]]) -> bool:
    """플로이드-워셜 결과에서 음수 사이클 감지."""
    # dist[i][i] < 0 이면 i를 포함하는 음수 사이클 존재
    return any(dist[i][i] < 0 for i in range(len(dist)))


if __name__ == "__main__":
    INF = float("inf")

    # 일반 케이스
    n = 4
    edges = [(1, 2, 3), (1, 3, 8), (2, 3, 2), (2, 4, 5), (3, 4, 1), (4, 1, 2)]
    dist = floyd_warshall(n, edges)
    for i in range(1, n + 1):
        print(dist[i][1:])
    # [0,   3,  5,  6]  (1에서 각 노드)
    # [7,   0,  2,  3]  (2에서 각 노드)
    # [5,   8,  0,  1]  (3에서 각 노드)
    # [2,   5,  7,  0]  (4에서 각 노드)

    print(has_negative_cycle(dist))  # False

    # 음수 사이클 감지
    edges_cycle = [(1, 2, 1), (2, 3, -3), (3, 1, 1)]
    dist2 = floyd_warshall(3, edges_cycle)
    print(has_negative_cycle(dist2))  # True
