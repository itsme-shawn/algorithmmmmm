# 시간초과

import sys

# sys.stdin = open("in.txt", "r")

read = sys.stdin.readline

def solution():
    n,m,inven = map(int, read().split()) # 세로, 가로, 인벤토리 블록 개수
    board = [list(map(int, read().split())) for _ in range(n)]

    # print(board)

    # 최소로 만들 수 있는 높이 ~ 최대로 만들 수 있는 높이 계산
    # 최소 높이 : min(board)
    # 최대 높이 : (높이들 합 + 인벤토리) // (n*m)
    # 루프 돌면서 시간 계산

    minn = int(1e9)
    summ = inven

    for row in board:
        minn = min(minn, min(row))
        summ += sum(row)

    maxx = summ // (n*m)

    # print(minn, maxx)

    res_h = 0
    res_time = int(1e9)

    for cur_h in range(minn, maxx+1):
        cur_time = 0
        # print("*********")
        for i in range(n):
            for j in range(m):
                # 시간 계산
                # print(f"{cur_h=}, {i=}, {j=}, {board[i][j]=}")
                diff = abs(board[i][j] - cur_h)
                # print(f"{cur_h=}, {diff=}")
                if cur_h < board[i][j]: # 제거
                    cur_time += 2 * diff
                    inven += diff
                elif cur_h > board[i][j]: # 추가
                    cur_time += diff
                    inven -= diff
        #         print(f"{cur_time=}, {inven=}")
        # print("======")
        # print(f"{cur_time=}, {res_time=}, {cur_h=}, {res_h=}")
        if cur_time <= res_time:
            res_time = cur_time
            res_h = cur_h
        
    # 출력 : 최소시간, 높이
    print(res_time, res_h)


if __name__ == "__main__":
    solution()