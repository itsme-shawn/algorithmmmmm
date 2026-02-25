from collections import deque

import sys
read = sys.stdin.readline

F,S,G,U,D = map(int ,read().split())

visited = [False] * (F+1)
visited[S] = True

dq = deque([(S,0)])

while dq:
    cur, d = dq.popleft()

    if cur == G:
        print(d)
        break

    for nxt in (cur+U, cur-D):
        if 1 <= nxt <= F and not visited[nxt]:
            visited[nxt] = True
            dq.append((nxt,d+1))

if cur != G:
    print("use the stairs")