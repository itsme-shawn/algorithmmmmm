from collections import deque

import sys
read = sys.stdin.readline

F,S,G,U,D = map(int ,read().split())

q = deque([(S,0)])
flag = False
cache = dict()

while q:
    # print(f"{q=}")
    cur, L = q.popleft()
    # print(f"{cur=}, {L=}")

    if cur == G:
        print(L)
        flag = True
        break
    elif cur < 1 or cur > F:
        continue

    for offset in [U,-D]:
        nxt = cur + offset
        if offset and 0 < nxt <= F and nxt not in cache:
            # print(f"append {cur=}, {offset=}, {nxt=}")
            cache[nxt] = True
            q.append((nxt, L+1))

if not flag:
    print("use the stairs")