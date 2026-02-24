# 20260224

'''
    숙련도(level) 범위 : 1 ~ max(diffs)
    주어진 level 로 통과할때까지 숙련도 낮추기

'''

def solution(diffs, times, limit):
    answer = 0
    
    lt = 1
    rt = max(diffs)
    
    def check(level):
        tmp = times[0]
        for i in range(1, len(diffs)):
            if diffs[i] <= level:
                tmp += times[i]
            else:
                tmp += (times[i-1] + times[i]) * (diffs[i] - level) + times[i]
                
        return tmp
                 
    
    while lt <= rt:
        mid = (lt + rt) // 2
        if check(mid) <= limit:
            answer = mid
            rt = mid - 1
        else:
            lt = mid + 1
    
    return answer


if __name__ == "__main__":
    test_cases = [
        ([1, 5, 3],                    [2, 4, 7],                  30,           3),
        ([1, 4, 4, 2],                 [6, 3, 8, 2],               59,           2),
        ([1, 328, 467, 209, 54],       [2, 7, 1, 4, 3],            1723,         294),
        ([1, 99999, 100000, 99995],    [9999, 9001, 9999, 9001],   3456789012,   39354),
    ]

    for i, (diffs, times, limit, expected) in enumerate(test_cases, 1):
        result = solution(diffs, times, limit)
        status = "O" if result == expected else "X"
        print(f"[{status}] case {i}: {result} (expected {expected})")