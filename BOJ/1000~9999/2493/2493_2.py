import sys

read = sys.stdin.readline

n = int(read())
b = list(map(int, read().split()))

stack = []
maxx = -1
ans = [0] * n

for i in range(n):
    if stack:
        if stack[-1][1] > b[i]:
            ans[i] = stack[-1][0] + 1
        else:
            while stack and stack[-1][1] < b[i]:
                stack.pop()
            if stack:
                ans[i] = stack[-1][0] + 1
            else:
                ans[i] = 0

    stack.append([i,b[i]]) # [인덱스, 높이]


print(" ".join(map(str,ans)))
