"""A deque that delegates its endpoint operations to LinkedList."""
from typing import Generic, Iterator, TypeVar

from linked_list import LinkedList

T = TypeVar("T")


class Deque(Generic[T]):
    """Add and remove values at either endpoint in constant time."""

    def __init__(self) -> None:
        self._items: LinkedList[T] = LinkedList()

    def __len__(self) -> int:
        return len(self._items)

    def __iter__(self) -> Iterator[T]:
        return iter(self._items)

    def append_left(self, value: T) -> None:
        self._items.append_left(value)

    def append(self, value: T) -> None:
        self._items.append(value)

    def pop_left(self) -> T:
        return self._items.pop_left()

    def pop(self) -> T:
        return self._items.pop()
