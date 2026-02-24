def solution(numbers, target):
    answer = 0

    n = len(numbers)

    def dfs(L, cur):
        nonlocal answer

        if L == n:
            if cur == target:
                answer += 1
            return

        dfs(L+1, cur + numbers[L])
        dfs(L+1, cur - numbers[L])
    
    dfs(0,0)


    return answer


if __name__ == "__main__":
    # numbers = [1, 1, 1, 1, 1]
    numbers = [4, 1, 2, 1]
    # target = 3
    target = 4
    print(solution(numbers, target))  # 5
