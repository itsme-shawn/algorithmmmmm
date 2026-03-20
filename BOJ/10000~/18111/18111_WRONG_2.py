import sys

# sys.stdin = open("in.txt", "r")

read = sys.stdin.readline

def solution():
    n,m,inven = map(int, read().split()) # 세로, 가로, 인벤토리 블록 개수
    board = [list(map(int, read().split())) for _ in range(n)]

    # print(board)

    # 최소로 만들 수 있는 높이 ~ 최대로 만들 수 있는 높이 계산
    # 최소 높이 : min(board)
    # 최대 높이 : max(board)
    # 루프 돌면서 시간 계산

    minn = int(1e9)
    maxx = 0

    for row in board:
        minn = min(minn, min(row))
        maxx = max(maxx, max(row))

    # print(minn, maxx)

    res_h = 0
    res_time = int(1e9)
    initial_inven = inven  # 초기 인벤토리 저장

    for cur_h in range(minn, maxx+1):
        cur_time = 0
        cur_inven = initial_inven  # 매번 초기화

        # print("*********")
        for i in range(n):
            for j in range(m):
                # 시간 계산
                # print(f"{cur_h=}, {i=}, {j=}, {board[i][j]=}")
                diff = abs(board[i][j] - cur_h)
                # print(f"{cur_h=}, {diff=}")
                if cur_h < board[i][j]: # 제거
                    cur_time += 2 * diff
                    cur_inven += diff
                elif cur_h > board[i][j]: # 추가
                    cur_time += diff
                    cur_inven -= diff
        #         print(f"{cur_time=}, {inven=}")
        # print("======")
        # print(f"{cur_time=}, {res_time=}, {cur_h=}, {res_h=}")
        if cur_inven >= 0 and cur_time <= res_time:  # 인벤 부족 체크
            res_time = cur_time
            res_h = cur_h
        
    # 출력 : 최소시간, 높이
    print(res_time, res_h)


if __name__ == "__main__":
    solution()