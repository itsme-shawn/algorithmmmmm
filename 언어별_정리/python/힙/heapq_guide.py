"""
Python heapq 정리.

오해 교정:
    heapq는 리스트를 "부분적으로만 정렬"한다.
    → heap[0]만 최솟값 보장. heap[1], heap[2], ... 는 정렬 순서 아님.
    → 리스트 직접 순회하면 순서 보장 안 됨. 반드시 heappop()으로 꺼낼 것.

내부 구조 (min-heap 이진 트리):
    heap = [1, 3, 2, 7, 4, 5, 6]
    인덱스   0  1  2  3  4  5  6

          1         <- heap[0] 만 최솟값 보장
        /   \\
       3     2
      / \\  / \\
     7   4 5   6

    부모 i -> 자식 2i+1, 2i+2
    자식 i -> 부모 (i-1)//2
    "부모 <= 자식" 만 보장. 형제 간 순서는 보장 안 됨.
"""

import heapq


# ─────────────────────────────────────────
# 1. 기본 API
# ─────────────────────────────────────────

def basic_api() -> None:
    h = []

    # 삽입: O(log N)
    heapq.heappush(h, 5)
    heapq.heappush(h, 1)
    heapq.heappush(h, 3)
    # 내부: [1, 5, 3]  ← 정렬 배열이 아님, heap 구조
    print(h)           # [1, 5, 3]  — heap[1]=5, heap[2]=3, 순서 보장 아님

    # 최솟값 조회 (꺼내지 않음): O(1)
    print(h[0])        # 1  ← 이것만 믿어도 됨

    # 최솟값 꺼내기: O(log N)
    print(heapq.heappop(h))  # 1
    print(heapq.heappop(h))  # 3
    print(heapq.heappop(h))  # 5

    # 리스트 → 힙 변환: O(N)  (heappush N번보다 빠름)
    nums = [7, 2, 9, 4, 1]
    heapq.heapify(nums)
    print(nums)   # [1, 2, 9, 4, 7]  — 완전 정렬 아님, heap 구조

    # 힙에서 N개 순서대로 꺼내기
    result = []
    while nums:
        result.append(heapq.heappop(nums))
    print(result)  # [1, 2, 4, 7, 9]  ← 이때 비로소 정렬 순서


# ─────────────────────────────────────────
# 2. 인덱스 직접 순회 vs heappop — 핵심 오해 교정
# ─────────────────────────────────────────

def index_vs_heappop_gotcha() -> None:
    """
    heapq 리스트를 그냥 for-loop으로 돌면 heap 순서가 아닌
    메모리 저장 순서로 접근된다.
    """
    h = []
    for v in [5, 1, 4, 2, 3]:
        heapq.heappush(h, v)

    print("내부 리스트:", h)       # [1, 2, 4, 5, 3]  — 정렬 아님

    # ❌ 잘못된 방법: 인덱스 직접 접근
    print("직접 순회:", [x for x in h])   # [1, 2, 4, 5, 3]  — 순서 보장 없음

    # ✅ 올바른 방법: heappop으로 꺼내기
    print("heappop:", [heapq.heappop(h) for _ in range(len(h))])  # [1, 2, 3, 4, 5]


# ─────────────────────────────────────────
# 3. max-heap (최대 힙)
# ─────────────────────────────────────────

def max_heap() -> None:
    """
    Python heapq는 min-heap만 지원.
    max-heap이 필요하면 값에 -1을 곱해 넣고, 꺼낼 때 다시 -1 곱함.
    """
    nums = [7, 2, 9, 4, 1]
    h = []
    for v in nums:
        heapq.heappush(h, -v)   # 음수로 변환해 삽입

    # 최댓값 조회: -h[0]
    print(-h[0])   # 9

    while h:
        print(-heapq.heappop(h), end=" ")  # 9 7 4 2 1
    print()


# ─────────────────────────────────────────
# 4. 튜플 힙 — 다중 키 정렬
# ─────────────────────────────────────────

def tuple_heap() -> None:
    """
    (우선순위, 데이터) 튜플로 삽입하면 우선순위 기준으로 정렬.
    우선순위가 같으면 두 번째 원소 비교 (두 번째도 같으면 세 번째...).
    데이터가 비교 불가 타입이면 (우선순위, 인덱스, 데이터) 형태 사용.
    """
    h = []
    tasks = [("task_C", 3), ("task_A", 1), ("task_B", 2)]
    for name, priority in tasks:
        heapq.heappush(h, (priority, name))

    while h:
        priority, name = heapq.heappop(h)
        print(f"priority={priority}, name={name}")
    # priority=1, name=task_A
    # priority=2, name=task_B
    # priority=3, name=task_C

    # 우선순위 같을 때 인덱스로 tie-breaking
    h2 = []
    for i, (name, priority) in enumerate(tasks):
        heapq.heappush(h2, (priority, i, name))  # i가 tie-breaker

    while h2:
        priority, _, name = heapq.heappop(h2)
        print(f"priority={priority}, name={name}")


# ─────────────────────────────────────────
# 5. heappushpop / heapreplace
# ─────────────────────────────────────────

def pushpop_and_replace() -> None:
    """
    heappushpop(h, x): push 후 pop. push+pop 따로 하는 것보다 빠름.
    heapreplace(h, x): pop 후 push. 힙이 비어있으면 에러.
    """
    h = [1, 3, 5, 7]
    heapq.heapify(h)

    # heappushpop: 삽입 후 최솟값 반환 (삽입할 값이 최솟값이면 그냥 반환)
    result = heapq.heappushpop(h, 2)  # 2 삽입 → 최솟값(1) 반환
    print(result)  # 1

    result = heapq.heappushpop(h, 0)  # 0 삽입 → 최솟값(0 자신) 반환
    print(result)  # 0

    # heapreplace: 최솟값 제거 후 새 값 삽입 (크기 유지)
    removed = heapq.heapreplace(h, 4)
    print(removed)  # 꺼낸 최솟값


# ─────────────────────────────────────────
# 6. 실전 패턴 1 — K번째 최솟값 / Top-K
# ─────────────────────────────────────────

def kth_smallest(nums: list, k: int) -> int:
    """K번째 최솟값. heapify + heappop k번."""
    h = nums[:]
    heapq.heapify(h)
    val = 0
    for _ in range(k):
        val = heapq.heappop(h)
    return val


def top_k_largest(nums: list, k: int) -> list:
    """
    상위 K개 최댓값 반환.
    방법 1: heapq.nlargest (내부적으로 최적화됨, 작은 K에 유리)
    방법 2: size-K min-heap 유지 (대용량 스트림에 유리)
    """
    # 방법 1 — 간결
    return heapq.nlargest(k, nums)

    # 방법 2 — 스트림에서 K개 유지
    # h = []
    # for v in nums:
    #     heapq.heappush(h, v)
    #     if len(h) > k:
    #         heapq.heappop(h)  # 최솟값 제거 → 항상 상위 K개만 유지
    # return sorted(h, reverse=True)


def kth_example() -> None:
    nums = [3, 1, 4, 1, 5, 9, 2, 6]
    print(kth_smallest(nums, 3))     # 2 (정렬: 1,1,2,3,4,5,6,9 → 3번째)
    print(top_k_largest(nums, 3))    # [9, 6, 5]


# ─────────────────────────────────────────
# 7. 실전 패턴 2 — 그리디 배정 (점수 내림차순 + 좋은 자원 순서대로)
# ─────────────────────────────────────────

def greedy_assignment(blocks: list[list], resources: list) -> int:
    """
    블록별 점수가 높을수록 좋은 자원을 배정하는 그리디.
    프로그래머스 172927 광물 캐기 패턴.

    blocks   : [[비용1, 비용2, ...], ...]  — 블록별 원소 리스트
    resources: [r0, r1, r2, ...]           — 좋은 순서대로 정렬된 자원 리스트
    """
    # 각 블록을 "최악의 자원으로 처리할 때 비용"으로 점수화
    scored = [(-sum(block), i) for i, block in enumerate(blocks)]
    heapq.heapify(scored)  # 점수 내림차순 (음수 → min-heap이 max처럼 동작)

    total = 0
    for resource in resources:
        if not scored:
            break
        _, idx = heapq.heappop(scored)  # 가장 어려운 블록
        total += sum(resource(x) for x in blocks[idx])
    return total


# ─────────────────────────────────────────
# 8. 실전 패턴 3 — Lazy Deletion (지연 삭제)
# ─────────────────────────────────────────

def lazy_deletion_example() -> None:
    """
    heapq는 임의 원소 삭제를 O(1)로 지원 안 함 (O(N) 탐색 필요).
    → "삭제 표시" 집합을 따로 두고 heappop 시 걸러내는 패턴.
    다익스트라의 outdated 항목 skip과 같은 원리.
    """
    h = []
    removed = set()  # 삭제된 항목 ID 집합

    for task_id, priority in [(1, 3), (2, 1), (3, 2)]:
        heapq.heappush(h, (priority, task_id))

    # task_id=2 를 "삭제"
    removed.add(2)

    # 유효한 최솟값 꺼내기
    while h:
        priority, task_id = heapq.heappop(h)
        if task_id in removed:
            continue  # 삭제된 항목 건너뜀
        print(f"처리: id={task_id}, priority={priority}")
        break
    # 처리: id=3, priority=2  (id=2는 제거됐으므로 다음 우선순위인 id=3)


# ─────────────────────────────────────────
# 9. 실전 패턴 4 — 중앙값 유지 (two heaps)
# ─────────────────────────────────────────

class MedianFinder:
    """
    스트림에서 중앙값을 O(log N)으로 유지.
    max-heap (하위 절반) + min-heap (상위 절반) 두 개로 관리.

    invariant:
        len(lo) == len(hi) 또는 len(lo) == len(hi) + 1
        lo의 최댓값 <= hi의 최솟값
    """

    def __init__(self):
        self.lo = []   # max-heap (하위 절반, 음수로 저장)
        self.hi = []   # min-heap (상위 절반)

    def add(self, num: int) -> None:
        # 1. lo에 삽입
        heapq.heappush(self.lo, -num)

        # 2. lo 최댓값이 hi 최솟값보다 크면 균형 조정
        if self.hi and -self.lo[0] > self.hi[0]:
            val = -heapq.heappop(self.lo)
            heapq.heappush(self.hi, val)

        # 3. 크기 균형 유지 (lo가 hi보다 최대 1개 많도록)
        if len(self.lo) > len(self.hi) + 1:
            val = -heapq.heappop(self.lo)
            heapq.heappush(self.hi, val)
        elif len(self.hi) > len(self.lo):
            val = heapq.heappop(self.hi)
            heapq.heappush(self.lo, -val)

    def median(self) -> float:
        if len(self.lo) == len(self.hi):
            return (-self.lo[0] + self.hi[0]) / 2.0
        return float(-self.lo[0])


def median_example() -> None:
    mf = MedianFinder()
    for v in [5, 2, 8, 1, 9]:
        mf.add(v)
        print(f"추가 {v} → 중앙값: {mf.median()}")
    # 추가 5 → 중앙값: 5.0
    # 추가 2 → 중앙값: 3.5   (2, 5)
    # 추가 8 → 중앙값: 5.0   (2, 5, 8)
    # 추가 1 → 중앙값: 3.5   (1, 2, 5, 8)
    # 추가 9 → 중앙값: 5.0   (1, 2, 5, 8, 9)


# ─────────────────────────────────────────
# 요약 치트시트
# ─────────────────────────────────────────
#
#  연산                        코드                          복잡도
# ─────────────────────────────────────────────────────────────────
#  삽입                        heappush(h, x)                O(log N)
#  최솟값 조회 (제거 안함)      h[0]                          O(1)
#  최솟값 꺼내기                heappop(h)                    O(log N)
#  리스트 → 힙                 heapify(h)                    O(N)
#  최솟값 교체                 heapreplace(h, x)             O(log N)
#  삽입 후 최솟값 꺼내기       heappushpop(h, x)             O(log N)
#  상위 K개                    heapq.nlargest(k, iterable)   O(N log K)
#  하위 K개                    heapq.nsmallest(k, iterable)  O(N log K)
#
#  ⚠️ 직접 순회 금지: for x in h  → heap 순서 보장 안 됨
#  ✅ 순서 보장: while h: heappop(h)
#
#  max-heap 패턴: heappush(h, -x) / -heappop(h)
#  튜플 정렬: heappush(h, (priority, data))
#  Lazy deletion: removed 집합 + heappop 시 skip

if __name__ == "__main__":
    print("=== 1. 기본 API ===")
    basic_api()

    print("\n=== 2. 인덱스 순회 vs heappop ===")
    index_vs_heappop_gotcha()

    print("\n=== 3. max-heap ===")
    max_heap()

    print("\n=== 4. 튜플 힙 ===")
    tuple_heap()

    print("\n=== 5. K번째 / Top-K ===")
    kth_example()

    print("\n=== 6. Lazy Deletion ===")
    lazy_deletion_example()

    print("\n=== 7. 중앙값 유지 ===")
    median_example()
