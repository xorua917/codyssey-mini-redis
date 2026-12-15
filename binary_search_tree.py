"""An unbalanced binary search tree over integer keys."""
from binary_tree import BinaryNode, BinaryTree


class BinarySearchTree(BinaryTree[int]):
    """Keep smaller keys on the left and larger keys on the right."""

    def __init__(self) -> None:
        super().__init__()

    def insert(self, key: int) -> bool:
        """Insert a new key and report whether the tree changed."""
        node, parent = self._locate(key)
        if node is not None:
            return False
        new_node = BinaryNode(key)
        if parent is None:
            self.root = new_node
        elif key < parent.value:
            parent.left = new_node
        else:
            parent.right = new_node
        return True

    def search(self, key: int) -> bool:
        """Follow the comparisons from the root to the matching node."""
        node, _ = self._locate(key)
        return node is not None

    def delete(self, key: int) -> bool:
        """Splice out the node, taking its successor first if it has two children."""
        node, parent = self._locate(key)
        if node is None:
            return False

        if node.left is not None and node.right is not None:
            parent = node
            successor = node.right
            while successor.left is not None:
                parent = successor
                successor = successor.left
            node.value = successor.value
            node = successor

        child = node.left if node.left is not None else node.right
        if parent is None:
            self.root = child
        elif parent.left is node:
            parent.left = child
        else:
            parent.right = child
        return True

    def _locate(self, key: int) -> tuple[BinaryNode[int] | None, BinaryNode[int] | None]:
        parent = None
        node = self.root
        while node is not None and key != node.value:
            parent = node
            node = node.left if key < node.value else node.right
        return node, parent
