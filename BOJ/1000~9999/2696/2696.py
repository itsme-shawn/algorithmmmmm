import sys
import heapq as hq
# sys.stdin = open("in.txt", "r")
read = sys.stdin.readline

T = int(read())
for _ in range(T):
    M = int(read()) # 수열의 크기
    heap = []
    result = []
    
    # 한 줄에 10개씩 입력이라서 개수 나눠서 받아얌
    nums = []
    for _ in range(M//10 + 1):
        nums.extend(list(map(int, read().split())))

    # nums 순회하면서 heap 처리
    for i in range(len(nums)): # ex) i=2 : 세번째수
        hq.heappush(heap, nums[i])

        if i == 0:
            result.append(nums[i])
        elif (i+1) % 2 == 1: # i 가 0이상 홀수이면
            temp = []
            for _ in range(i//2): # ex) 
                temp.append(hq.heappop(heap))
            n = hq.heappop(heap)
            result.append(n)
            temp.append(n)
            for t in temp:
                hq.heappush(heap, t)

    for i in range(len(result)//10+1):
        if i == 0:
            print(len(result))
        print(" ".join(map(str,result[i*10:i*10+10])))

# 최소힙 최대힙 두 개로 좀 더 간결하게 풀 수 있는듯