import sys

read = sys.stdin.readline


def solution():
    n = int(read())
    nums = list(map(int, read().split()))

    # dp[j]: 0번에서 j번까지 도달할 때 필요한 최소 K
    dp = [0] + [float("inf")] * (n - 1)
    for j in range(1, n):
        cur = nums[j]
        best = float("inf")
        for i in range(j):
            # i->j 점프 시 필요한 힘과 이전 최대값을 비교해 최소 K 갱신
            cost = (j - i) * (1 + abs(nums[i] - cur))
            best = min(best, max(dp[i], cost))
        dp[j] = best

    print(dp[-1])


if __name__ == "__main__":
    solution()
