import sys
# sys.stdin = open("in.txt", "r")
read = sys.stdin.readline

n = int(read())
wines = [0]
for _ in range(n):
    wines.append(int(read()))

dp = [[0] * 3 for _ in range(n+1)]

'''
i번째 상황의 최댓값
dp[i][0] : 연속 0잔 (i 안 마심)
dp[i][1] : 연속 1잔 (i-1 안 마시고, i 를 마심)
dp[i][2] : 연속 2잔 (i-2 안 마시고, i-1,i 를 마심)
'''

dp[1][0] = 0
dp[1][1] = wines[1]
dp[1][2] = wines[1]

for i in range(2,n+1):
    dp[i][0] = max(dp[i-1][0], dp[i-1][1], dp[i-1][2])
    dp[i][1] = dp[i-1][0] + wines[i]
    dp[i][2] = dp[i-1][1] + wines[i]

print(max(dp[n]))