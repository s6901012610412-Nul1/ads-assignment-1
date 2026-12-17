from __future__ import annotations


def sum_divisible_in_range(low: int, high: int, k: int) -> int:
    if k <= 0:
        raise ValueError("k must be a positive integer")
    if low > high:
        return 0

    def sum_up_to(n: int) -> int:
        m = n // k
        return k * (m * (m + 1) // 2)

    return sum_up_to(high) - sum_up_to(low - 1)


def find_balance_point(weights: list[int]) -> int:
    total_weight = sum(weights)
    left_weight = 0

    for i, weight in enumerate(weights):
        right_weight = total_weight - left_weight - weight
        if left_weight == right_weight:
            return i
        left_weight += weight
    


def has_schedule_conflict(slots: list[tuple[int, int]]) -> bool:
    """Return True if any two half-open time slots [start, end) overlap; False otherwise.

    - Each slot is a tuple (start, end) with start < end.
    - Touching boundaries do NOT overlap: (1, 3) and (3, 5) -> False.
    - Identical or partially overlapping slots DO overlap: (2, 5) and (4, 7) -> True.
    - Empty list or a single slot has no conflict (-> False).

    Target Time Complexity: O(n log n)
    """
    # TODO (Commit 5): Implement in O(n log n) time without checking all pairs
    pass
