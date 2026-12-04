"""Stable recursive merge sort for parcel dictionaries."""
from __future__ import annotations
from typing import Callable, TypeVar
T = TypeVar("T")

def merge_sort(items: list[T], key: Callable[[T], object], reverse: bool = False) -> list[T]:
    """Return a stable sorted copy; O(n log n) time and O(n) auxiliary space."""
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left = merge_sort(items[:mid], key, reverse)
    right = merge_sort(items[mid:], key, reverse)
    merged: list[T] = []
    i = j = 0
    while i < len(left) and j < len(right):
        a, b = key(left[i]), key(right[j])
        take_left = a >= b if reverse else a <= b
        if take_left:
            merged.append(left[i]); i += 1
        else:
            merged.append(right[j]); j += 1
    return merged + left[i:] + right[j:]
