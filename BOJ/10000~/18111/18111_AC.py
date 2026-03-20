import sys

read = sys.stdin.readline


def solution():
    n, m, b = map(int, read().split())
    freq = [0] * 257  # 각 높이(0~256)별 블록 개수

    min_h, max_h = 256, 0
    for _ in range(n):
        row = list(map(int, read().split()))
        for h in row:
            freq[h] += 1
        min_h = min(min_h, min(row))
        max_h = max(max_h, max(row))

    best_time = float("inf")
    best_h = 0

    # 높이 후보: 현재 최소~최대
    for target in range(min_h, max_h + 1):
        remove_blocks = 0
        add_blocks = 0

        for h in range(257):
            if freq[h] == 0:
                continue
            diff = h - target
            if diff > 0:
                remove_blocks += diff * freq[h]  # 제거: 2초 소요, 인벤토리 증가
            elif diff < 0:
                add_blocks -= diff * freq[h]  # 추가: 1초 소요, 인벤토리 감소

        if remove_blocks + b < add_blocks:
            continue

        cur_time = remove_blocks * 2 + add_blocks

        if cur_time < best_time or (cur_time == best_time and target > best_h):
            best_time = cur_time
            best_h = target

    print(best_time, best_h)


if __name__ == "__main__":
    solution()
