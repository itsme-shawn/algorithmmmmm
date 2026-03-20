"""
위상 정렬 (Topological Sort).
- DAG(방향 비순환 그래프)에서 노드를 선후관계에 맞게 정렬
- BFS 기반 (Kahn's algorithm): 진입차수 0인 노드부터 처리
- DFS 기반: 재귀 후 스택에 push → 역순이 위상 정렬 순서
- 사이클 감지: BFS 결과 노드 수 < 전체 노드 수 이면 사이클 존재
"""

from collections import deque
from typing import List, Optional


def topological_sort_bfs(n: int, graph: List[List[int]], indegree: List[int]) -> Optional[List[int]]:
    """BFS(Kahn's algorithm) 기반 위상 정렬.

    핵심 패턴:
        1. 진입차수 0인 노드를 큐에 삽입
        2. 큐에서 꺼내며 인접 노드의 진입차수 -1
        3. 진입차수가 0이 된 노드를 큐에 삽입
        4. 결과 길이 < n 이면 사이클 존재
    """
    # n        : 노드 수 (1-indexed)
    # graph    : 방향 인접 리스트. graph[u] = [v, ...] (u -> v)
    # indegree : 각 노드의 진입차수 (indegree[i] = i로 들어오는 간선 수)
    # return   : 위상 정렬 순서 리스트. 사이클이 있으면 None

    q = deque()
    for i in range(1, n + 1):
        if indegree[i] == 0:
            q.append(i)

    order = []
    while q:
        cur = q.popleft()
        order.append(cur)
        for nxt in graph[cur]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                q.append(nxt)

    return order if len(order) == n else None  # None이면 사이클 존재


def topological_sort_dfs(n: int, graph: List[List[int]]) -> Optional[List[int]]:
    """DFS 기반 위상 정렬.

    핵심 패턴:
        - 재귀 호출이 끝난 후 스택에 push
        - 스택을 역순으로 읽으면 위상 정렬 순서
        - 방문 상태를 0(미방문)/1(방문 중)/2(완료)로 구분해 사이클 감지
    """
    # n      : 노드 수 (1-indexed)
    # graph  : 방향 인접 리스트
    # return : 위상 정렬 순서 리스트. 사이클이 있으면 None

    # 0: 미방문, 1: 방문 중(현재 경로), 2: 완료
    state = [0] * (n + 1)
    stack = []
    has_cycle = [False]

    def dfs(v: int) -> None:
        state[v] = 1  # 방문 중
        for nxt in graph[v]:
            if state[nxt] == 1:   # 현재 경로에서 재방문 → 사이클
                has_cycle[0] = True
                return
            if state[nxt] == 0:
                dfs(nxt)
                if has_cycle[0]:
                    return
        state[v] = 2
        stack.append(v)  # 모든 후속 노드 처리 후 push

    for i in range(1, n + 1):
        if state[i] == 0:
            dfs(i)

    return None if has_cycle[0] else stack[::-1]  # 역순이 위상 정렬 순서


if __name__ == "__main__":
    # 예시: 1->2, 1->3, 2->4, 3->4  (선수과목 구조)
    n = 4
    edges = [(1, 2), (1, 3), (2, 4), (3, 4)]

    # BFS 방식
    graph_bfs = [[] for _ in range(n + 1)]
    indegree = [0] * (n + 1)
    for u, v in edges:
        graph_bfs[u].append(v)
        indegree[v] += 1
    print(topological_sort_bfs(n, graph_bfs, indegree))  # [1, 2, 3, 4] or [1, 3, 2, 4]

    # DFS 방식
    graph_dfs = [[] for _ in range(n + 1)]
    for u, v in edges:
        graph_dfs[u].append(v)
    print(topological_sort_dfs(n, graph_dfs))  # [1, 3, 2, 4] or [1, 2, 3, 4]

    # 사이클 감지 예시
    graph_cycle = [[] for _ in range(3 + 1)]
    for u, v in [(1, 2), (2, 3), (3, 1)]:
        graph_cycle[u].append(v)
    print(topological_sort_dfs(3, graph_cycle))  # None (사이클 존재)
