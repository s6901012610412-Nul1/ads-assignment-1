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
    if len(slots) <= 1:
        return False

    sorten_slots = sorted(slots)
    for i in range(1, len(sorten_slots)):
        if sorten_slots[i][0] < sorten_slots[i - 1][1]:
            return True

    return False
