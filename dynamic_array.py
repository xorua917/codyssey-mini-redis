"""An indexed array that grows by allocating and copying its own slots."""
from __future__ import annotations

from typing import Generic, Iterator, TypeVar, cast

T = TypeVar("T")


class DynamicArray(Generic[T]):
    """Track the number of used slots independently from capacity."""

    def __init__(self, capacity: int = 2) -> None:
        if capacity < 1:
            raise ValueError("capacity must be positive")
        self._slots: list[T | None] = [None] * capacity
        self._size = 0

    def __len__(self) -> int:
        return self._size

    @property
    def capacity(self) -> int:
        return len(self._slots)

    def __iter__(self) -> Iterator[T]:
        for position in range(self._size):
            yield cast(T, self._slots[position])

    def __getitem__(self, position: int) -> T:
        return cast(T, self._slots[self._checked_position(position)])

    def __setitem__(self, position: int, value: T) -> None:
        self._slots[self._checked_position(position)] = value

    def append(self, value: T) -> None:
        """Add a value, explicitly doubling the backing array when full."""
        if self._size == len(self._slots):
            larger: list[T | None] = [None] * (2 * len(self._slots))
            for position in range(self._size):
                larger[position] = self._slots[position]
            self._slots = larger
        self._slots[self._size] = value
        self._size += 1

    def pop(self) -> T:
        """Remove the last used value and clear its backing slot."""
        if self._size == 0:
            raise IndexError("pop from an empty array")
        self._size -= 1
        value = cast(T, self._slots[self._size])
        self._slots[self._size] = None
        return value

    def _checked_position(self, position: int) -> int:
        if position < 0:
            position += self._size
        if not 0 <= position < self._size:
            raise IndexError("array position out of range")
        return position
