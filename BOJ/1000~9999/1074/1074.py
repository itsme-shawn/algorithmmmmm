import sys
read = sys.stdin.readline

def func(n, r, c):
    # 더 이상 쪼갤 수 없는 1x1 칸이면 0번째 방문
    if n == 0:
        return 0

    half = 2 ** (n - 1)        # 현재 정사각형 한 변 길이의 절반
    block = half * half        # 한 사분면 안에 들어있는 칸 수

    # 1번 사분면: 왼쪽 위
    if r < half and c < half:
        return func(n - 1, r, c)

    # 2번 사분면: 오른쪽 위
    elif r < half and c >= half:
        return block + func(n - 1, r, c - half)

    # 3번 사분면: 왼쪽 아래
    elif r >= half and c < half:
        return 2 * block + func(n - 1, r - half, c)

    # 4번 사분면: 오른쪽 아래
    else:
        return 3 * block + func(n - 1, r - half, c - half)

if __name__ == "__main__":
    N, r, c = map(int, read().split())
    print(func(N, r, c))