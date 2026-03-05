"""
meetings : 시작시간 정렬
heap : 회의실의 끝 시간 min heap

heap[0] (회의실 끝 시간 중 최소값)

- 기존 회의실 사용 : heap[0] (진행된 회의의 끝 시간중 최소) <= start
  맨 처음에 meetings 를 시작시간 순으로 정렬했기 때문에 위 논리가 맞음
  heappop (기존 회의실 사용이므로 기존 데이터 삭제)

- 새 회의실 사용
  heap[0] > start → 모든 방이 사용 중
  카운트 증가

공통적으로 heap 에 push
"""

import sys
import heapq as hq


# ─── solution 함수 ────────────────────────────────────────────────────
def solution(meetings):
    """
    최소 회의실 개수를 반환한다.
    :param meetings: [(시작, 끝), ...] 형태의 회의 목록
    :return: 필요한 최소 회의실 개수
    """
    meetings.sort()
    room = 0
    heap = []  # 회의실의 끝나는 시간 저장

    for start, end in meetings:
        if heap and heap[0] <= start:  # 기존 회의실 사용
            hq.heappop(heap)
            hq.heappush(heap, end)
        else:  # 새 회의실 사용
            room += 1
            hq.heappush(heap, end)

    return room


# ─── main ─────────────────────────────────────────────────────────────
if __name__ == "__main__":

    if sys.stdin.isatty():
        # ── 로컬 실행: 인라인 테스트 케이스 ──────────────────────────
        tests = [
            (
                [(0, 30), (5, 10), (15, 20)],
                2,
            ),
            (
                [(0, 10), (10, 20), (20, 30)],
                1,
            ),
            (
                [(1, 5), (2, 6), (3, 7), (4, 8)],
                4,
            ),
        ]

        pass_count = 0
        for i, (inputs, expected) in enumerate(tests, 1):
            result = solution(inputs)
            ok = result == expected
            got = str(result)
            exp = str(expected)
            print(f"[{'PASS' if ok else 'FAIL'}] TC{i} | expected={exp} | got={got}")
            if ok:
                pass_count += 1

        print(f"\n결과: {pass_count}/{len(tests)} 통과")

    else:
        # ── BOJ 제출: 표준 입력 (파이프 감지 시 자동 실행) ────────────
        # sys.stdin = open("input.txt", "r")  # 파일 입력 시 주석 해제
        input = sys.stdin.readline
        n = int(input())
        meetings = [tuple(map(int, input().split())) for _ in range(n)]
        print(solution(meetings))
