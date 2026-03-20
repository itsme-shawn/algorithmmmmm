"""
그래프 탐색 기본기.
- 인접 리스트 입력 -> BFS 최단거리, DFS 방문 순서
- 백트래킹(방문 해제) DFS -> 모든 경로 탐색
- Grid BFS -> 2D 격자 최단거리
- Multi-source BFS -> 여러 시작점 동시 탐색
- 연결 요소 개수 -> 전체 노드 순회하며 컴포넌트 카운트
"""

from collections import deque
from typing import List
d

def build_graph(n: int, edges: List[tuple[int, int]]) -> List[List[int]]:
    # n       : 노드 수 (1-indexed, graph 크기는 n+1)
    # edges   : (a, b) 무방향 간선 목록
    # return  : 정렬된 인접 리스트 (index 0 미사용)
    graph = [[] for _ in range(n + 1)]
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)
    for adj in graph:
        adj.sort()
    return graph


def bfs(start: int, graph: List[List[int]]) -> List[int]:
    """무가중치 최단거리. 방문하지 못하는 노드는 -1."""
    # start  : 탐색 시작 노드
    # graph  : 인접 리스트
    # return : dist[i] = start에서 i까지 최단 거리 (-1이면 미방문)

    dist = [-1] * len(graph)
    dist[start] = 0
    q = deque([start])
    while q:
        cur = q.popleft()
        for nxt in graph[cur]:
            if dist[nxt] == -1:
                dist[nxt] = dist[cur] + 1
                q.append(nxt)
    return dist


def dfs(start: int, graph: List[List[int]]) -> List[int]:
    """스택 반복 DFS. 방문 순서를 리턴."""
    # start  : 탐색 시작 노드
    # graph  : 인접 리스트
    # return : 방문 순서 리스트

    order = []
    stack = [start]
    visited = [False] * len(graph)
    visited[start] = True
    while stack:
        cur = stack.pop()
        order.append(cur)
        for nxt in reversed(graph[cur]):  # 작은 번호 먼저 꺼내려면 역순 push
            if not visited[nxt]:
                visited[nxt] = True
                stack.append(nxt)
    return order


def dfs_recursive(cur: int, graph: List[List[int]], visited: List[bool], order: List[int]) -> None:
    """재귀 기반 DFS. 방문 순서를 order에 누적."""
    # cur     : 현재 노드
    # graph   : 인접 리스트
    # visited : 방문 여부 배열 (호출 전 visited[start]=True 세팅 필요)
    # order   : 방문 순서가 누적되는 결과 리스트 (in-out 파라미터)

    visited[cur] = True
    order.append(cur)
    for nxt in graph[cur]:
        if not visited[nxt]:
            dfs_recursive(nxt, graph, visited, order)


def dfs_backtrack(cur: int, end: int, graph: List[List[int]], visited: List[bool], path: List[int], all_paths: List[List[int]]) -> None:
    """백트래킹 DFS: 방문 해제로 모든 단순 경로 탐색.

    핵심 패턴:
        visited[nxt] = True   # 방문 표시
        재귀 호출
        visited[nxt] = False  # 되돌아올 때 해제 → 다른 경로에서 재방문 가능

    사용 예: 출발-도착 간 모든 단순 경로, 순열, N-Queens 등
    """
    # cur       : 현재 노드
    # end       : 목표 노드
    # graph     : 인접 리스트
    # visited   : 현재 경로에서 방문 여부 (호출 전 visited[start]=True 세팅 필요)
    # path      : 현재까지의 경로 (in-out 파라미터, 호출 전 [start] 로 초기화)
    # all_paths : 발견된 모든 경로가 누적되는 결과 리스트 (in-out 파라미터)

    if cur == end:
        all_paths.append(path[:])  # 현재 경로 복사 저장
        return

    for nxt in graph[cur]:
        if not visited[nxt]:
            visited[nxt] = True
            path.append(nxt)
            dfs_backtrack(nxt, end, graph, visited, path, all_paths)
            path.pop()            # 경로에서 제거
            visited[nxt] = False  # 방문 해제


def bfs_grid(grid: List[List[int]], sr: int, sc: int) -> List[List[int]]:
    """2D 격자 BFS 최단거리.

    핵심 패턴:
        - 노드 = (row, col) 좌표
        - 이동 방향을 DR/DC 상수로 관리
        - 격자 범위 체크 + 벽/방문 여부 체크
    """
    # grid   : 2D 격자. 0=이동 가능, 1=벽
    # sr, sc : 시작 행/열 (0-indexed)
    # return : dist[r][c] = (sr,sc)에서 (r,c)까지 최단 거리 (-1이면 미방문 또는 벽)

    R, C = len(grid), len(grid[0])
    DR = (-1, 1, 0, 0)  # 상하좌우 행 이동량
    DC = (0, 0, -1, 1)  # 상하좌우 열 이동량

    dist = [[-1] * C for _ in range(R)]
    if grid[sr][sc] == 1:
        return dist  # 시작점이 벽

    dist[sr][sc] = 0
    q = deque([(sr, sc)])
    while q:
        r, c = q.popleft()
        for dr, dc in zip(DR, DC):
            nr, nc = r + dr, c + dc
            if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == 0 and dist[nr][nc] == -1:
                dist[nr][nc] = dist[r][c] + 1
                q.append((nr, nc))
    return dist


def bfs_multi_source(sources: List[tuple[int, int]], graph: List[List[int]]) -> List[int]:
    """Multi-source BFS: 여러 시작점에서 동시에 탐색.

    핵심 패턴:
        - 모든 시작점을 거리 0으로 초기화한 후 큐에 한꺼번에 삽입
        - 이후 로직은 단일 출발 BFS와 동일
    사용 예: 가장 가까운 출발지까지의 거리 (토마토, 불 번지기 등)
    """
    # sources : 시작 노드 목록
    # graph   : 인접 리스트
    # return  : dist[i] = 가장 가까운 source에서 i까지 최단 거리 (-1이면 미방문)

    dist = [-1] * len(graph)
    q = deque()
    for s in sources:
        dist[s] = 0
        q.append(s)

    while q:
        cur = q.popleft()
        for nxt in graph[cur]:
            if dist[nxt] == -1:
                dist[nxt] = dist[cur] + 1
                q.append(nxt)
    return dist


def count_components(n: int, graph: List[List[int]]) -> int:
    """연결 요소(컴포넌트) 개수 반환.

    핵심 패턴:
        - 전체 노드를 순회하며 미방문 노드에서 BFS/DFS 시작
        - BFS/DFS 한 번 = 컴포넌트 1개
    사용 예: 섬의 개수, 독립된 그룹 수 등
    """
    # n      : 노드 수 (1-indexed)
    # graph  : 인접 리스트
    # return : 연결 요소 개수

    visited = [False] * (n + 1)
    count = 0

    def bfs(start: int) -> None:
        q = deque([start])
        visited[start] = True
        while q:
            cur = q.popleft()
            for nxt in graph[cur]:
                if not visited[nxt]:
                    visited[nxt] = True
                    q.append(nxt)

    for i in range(1, n + 1):
        if not visited[i]:
            bfs(i)
            count += 1

    return count


if __name__ == "__main__":
    n = 5
    edges = [(1, 2), (1, 3), (2, 4), (3, 5)]
    g = build_graph(n, edges)
    print(bfs(1, g))  # [-1, 0, 1, 1, 2, 2] (index 0 unused)
    print(dfs(1, g))  # [1, 2, 4, 3, 5]

    visited = [False] * (n + 1)
    order = []
    dfs_recursive(1, g, visited, order)
    print(order)  # [1, 2, 4, 3, 5]

    # 백트래킹: 1 -> 5 로 가는 모든 경로
    all_paths = []
    visited2 = [False] * (n + 1)
    visited2[1] = True
    dfs_backtrack(1, 5, g, visited2, [1], all_paths)
    print(all_paths)  # [[1, 2, 4, 3, 5], [1, 3, 5]]

    # Grid BFS: (0,0) 에서 출발, 1은 벽
    grid = [
        [0, 0, 1, 0],
        [0, 1, 0, 0],
        [0, 0, 0, 1],
    ]
    d = bfs_grid(grid, 0, 0)
    for row in d:
        print(row)
    # [0, 1, -1,  4]
    # [1, -1,  4,  5]  (벽 우회)
    # [2,  3,  4, -1]

    # Multi-source BFS: 노드 1, 4 에서 동시 출발
    print(bfs_multi_source([1, 4], g))  # [-1, 0, 1, 1, 0, 1]

    # 연결 요소 개수
    n2 = 6
    edges2 = [(1, 2), (3, 4)]  # {1,2}, {3,4}, {5}, {6} → 4개
    g2 = build_graph(n2, edges2)
    print(count_components(n2, g2))  # 4
