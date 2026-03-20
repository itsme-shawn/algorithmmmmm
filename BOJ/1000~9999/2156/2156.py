import sys
# sys.stdin = open("in.txt", "r")
read = sys.stdin.readline

n = int(read())
wines = [0]
for _ in range(n):
    wines.append(int(read()))

dp = [0] * (n+1)

dp[1] = wines[1]
if n >= 2:
    dp[2] = wines[1] + wines[2]

for i in range(3, n+1):
    # i번째를 안 마시는 경우
    c1 = dp[i-1]

    # i-1번째를 안 마시고(=dp[i-2]), i번째를 마시는 경우
    c2 = dp[i-2] + wines[i]

    # i-2번째를 안 마시고, i-1,i 번째를 마시는 경우
    c3 = dp[i-3] + wines[i-1] + wines[i]

    dp[i] = max(c1,c2,c3)

print(dp[n])
