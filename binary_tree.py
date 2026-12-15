"""An unordered binary tree with four iterative traversal orders."""
from __future__ import annotations

from typing import Generic, Iterator, TypeVar

from linked_deque import Deque

T = TypeVar("T")


class BinaryNode(Generic[T]):
    """A value and up to two children."""

    def __init__(
        self, value: T, left: BinaryNode[T] | None = None, right: BinaryNode[T] | None = None
    ) -> None:
        self.value = value
        self.left = left
        self.right = right


class BinaryTree(Generic[T]):
    """Traverse the same collection of nodes using different visit orders."""

    def __init__(self, root: BinaryNode[T] | None = None) -> None:
        self.root = root

    def preorder(self) -> Iterator[T]:
        """Visit the node before either child."""
        if self.root is None:
            return
        stack = [self.root]
        while stack:
            node = stack.pop()
            yield node.value
            if node.right is not None:
                stack.append(node.right)
            if node.left is not None:
                stack.append(node.left)

    def inorder(self) -> Iterator[T]:
        """Visit the left subtree, the node, then the right subtree."""
        stack: list[BinaryNode[T]] = []
        node = self.root
        while stack or node is not None:
            while node is not None:
                stack.append(node)
                node = node.left
            node = stack.pop()
            yield node.value
            node = node.right

    def postorder(self) -> Iterator[T]:
        """Schedule each node to be emitted after both children."""
        if self.root is None:
            return
        stack = [(self.root, False)]
        while stack:
            node, visited_children = stack.pop()
            if visited_children:
                yield node.value
                continue
            stack.append((node, True))
            if node.right is not None:
                stack.append((node.right, False))
            if node.left is not None:
                stack.append((node.left, False))

    def level_order(self) -> Iterator[T]:
        """Visit each row left to right, reusing the deque as a queue."""
        if self.root is None:
            return
        queue: Deque[BinaryNode[T]] = Deque()
        queue.append(self.root)
        while queue:
            node = queue.pop_left()
            yield node.value
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
