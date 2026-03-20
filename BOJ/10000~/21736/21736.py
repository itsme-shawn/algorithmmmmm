import sys
from collections import deque

# sys.stdin = open("in.txt","r")

read = sys.stdin.readline


def solution():
    n,m = map(int, read().split())
    board = [list(input()) for _ in range(n)]

    dx = [-1,0,1,0]
    dy = [0,1,0,-1]

    # print(board)

    q = deque()
    visited = [[False] * m for _ in range(n)]

    for i in range(n):
        for j in range(m):
            if board[i][j] == 'I':
                q.append((i,j))

    res = 0
    
    while q:
        cx, cy = q.pop()
        for i in range(4):
            nx = cx + dx[i]
            ny = cy + dy[i]
            if 0<=nx<n and 0<=ny<m and not visited[nx][ny] and board[nx][ny] != 'X':
                visited[nx][ny] = True
                q.append((nx,ny))

                if board[nx][ny] == 'P':
                    res += 1
    
    if res:
        print(res)
    else:
        print("TT")


if __name__ == "__main__":
    solution()
