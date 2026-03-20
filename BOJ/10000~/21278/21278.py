import sys
from itertools import combinations
from collections import deque
# sys.stdin = open("in.txt", "r")

read = sys.stdin.readline

n, m = map(int, read().split())

graph = dict()

for _ in range(m):
    a, b = map(int, read().split())
    graph[a] = graph.get(a, []) + [b]
    graph[b] = graph.get(b, []) + [a]

dist = [[0] * (n+1) for _ in range(n+1)]

# 각 정점에서 다른 정점까지의 최단거리 계산
def bfs(start):
    q = deque()
    q.append(start)
    while q:
        cv = q.popleft()
        for nv in graph[cv]:
            if not dist[start][nv] and nv != start:
                dist[start][nv] = dist[start][cv] + 1
                q.append(nv)

for i in range(1, n+1):
    bfs(i)

minn = float('inf')

for combi in combinations(range(1,n+1), 2):
    m1, m2 = combi
    temp = 0
    for i in range(1, n+1): # 정점순회
        if dist[i][m1] < dist[i][m2]:
            temp += dist[i][m1] * 2
        else:
            temp += dist[i][m2] * 2       
        # print(f"{m1=}, {m2=}, {i=}, {dist[i][m1]=} {dist[i][m2]=}, {temp=}")
    if temp < minn:
        minn = temp
        res1 = m1
        res2 = m2
        
print(res1,res2,minn)
