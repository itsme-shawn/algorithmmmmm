'''반례
5   
9 6 5 7 4

내 답 : 0 1 1 1 4
정답  : 0 1 2 1 4
'''

import sys

read = sys.stdin.readline

n = int(read())
b = list(map(int, read().split()))

temp = []
maxx = -1
ans = [0] * n

for i in range(n-1, -1, -1):
    if not temp:
        temp.append(i)
        maxx = b[i]
    else:
        if b[i] >= maxx:
            while temp:
                ans[temp.pop()] = i+1
            maxx = b[i]
        temp.append(i)

print(" ".join(map(str,ans)))
