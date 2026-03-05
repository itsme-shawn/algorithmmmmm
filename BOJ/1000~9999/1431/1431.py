import sys
# sys.stdin = open("in.txt", "r")
read = sys.stdin.readline

n = int(read())
serials = [read().rstrip() for _ in range(n)]

# 2번 조건 (숫자 자릿수 합)
def get_digitsum(num:str):
    summ = 0
    for v in list(num):
        if ord('0') <= ord(v) <= ord('9'): # v 가 숫자라면
            summ += int(v)
    return summ

serials.sort(key=lambda x : (len(x), get_digitsum(x), x))
# 마지막 세 번째 조건에서 내림차순 조건이라면 x[::-1] 로 해야함

for ans in serials:
    print(ans)

# 커스텀 정렬에 대해서 좀 더 공부
# from functools import cmp_to_key 에 대해서도 조사

