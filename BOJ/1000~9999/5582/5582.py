import sys

read = sys.stdin.readline


def solution():
    a = read().strip()
    b = read().strip()

    if not a or not b:
        print(0)
        return

    if len(a) < len(b):
        a, b = b, a

    prev = [0] * (len(b) + 1)
    best = 0

    for ca in a:
        cur = [0] * (len(b) + 1)
        for j, cb in enumerate(b, 1):
            if ca == cb:
                cur[j] = prev[j - 1] + 1
                if cur[j] > best:
                    best = cur[j]
        prev = cur

    print(best)


if __name__ == "__main__":
    solution()
