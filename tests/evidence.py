"""Reproduce the terminal output and direct data-structure checks."""
from __future__ import annotations

import argparse
from pathlib import Path
import subprocess
import sys

from binary_search_tree import BinarySearchTree
from binary_tree import BinaryNode, BinaryTree
from dynamic_array import DynamicArray
from hash_map import HashMap
from linked_deque import Deque
from linked_list import LinkedList
from min_heap import MinHeap

CLI_INPUT = "\n".join((
    "DBSIZE",
    "KEYS",
    "SET station Seoul",
    "get station",
    'SET station "Seoul Central"',
    "GET station",
    "EXISTS station",
    "eXiStS harbor",
    "SET river Han",
    "KEYS",
    "DBSIZE",
    "DEL river",
    "DEL river",
    "GET river",
    "DBSIZE",
    "LoOkUp",
    "GeT",
    "KeYs *",
    "quit",
    "",
))


def run_cli(commands: str) -> bytes:
    """Run the actual entry point and return its stdout bytes."""
    entry = Path(__file__).resolve().parents[1] / "main.py"
    result = subprocess.run(
        (sys.executable, "-X", "utf8", str(entry)),
        input=commands.encode("utf-8"),
        capture_output=True,
        timeout=5,
        check=True,
    )
    if result.stderr:
        raise RuntimeError(result.stderr.decode("utf-8"))
    return result.stdout


def check_linked_list() -> None:
    """Remove a middle node, then move another node to the front."""
    items: LinkedList[str] = LinkedList()
    items.append("봄")
    summer = items.append("여름")
    autumn = items.append("가을")
    items.append("겨울")

    def show(label: str, expected: list[str]) -> None:
        forward = list(items)
        backward = list(reversed(items))
        assert forward == expected and backward == expected[::-1]
        print(f"{label} · 앞에서부터: {' '.join(forward)}")
        print(f"{label} · 뒤에서부터: {' '.join(backward)}")

    removed = items.remove(summer)
    assert removed == "여름"
    show("여름 삭제", ["봄", "가을", "겨울"])
    items.move_to_front(autumn)
    show("가을을 맨 앞으로 이동", ["가을", "봄", "겨울"])


def check_collision() -> None:
    """Observe two distinct keys in one bucket before and after deletion."""
    store = HashMap()
    store.put("a", "apple")
    store.put("i", "iris")
    left = store.bucket_index("a")
    right = store.bucket_index("i")
    assert store.bucket_count == 8 and left == right
    assert store.get("a") == "apple" and store.get("i") == "iris"
    print(f"버킷 {store.bucket_count}개 · 저장 {len(store)}개")
    print(f"a → 버킷 {left} · 조회 {store.get('a')}")
    print(f"i → 버킷 {right} · 조회 {store.get('i')}")
    deleted = store.delete("a")
    assert deleted and store.get("a") is None and store.get("i") == "iris"
    print(f"a 삭제 후 · 존재 a={int(store.exists('a'))} · i 조회 {store.get('i')}")


def check_resize() -> None:
    """Observe the strict threshold and read every entry after doubling."""
    store = HashMap()
    entries = (
        ("pen", "red"), ("paper", "white"), ("ink", "navy"),
        ("desk", "oak"), ("book", "blue"), ("clip", "silver"), ("tape", "yellow"),
    )
    for key, value in entries[:-1]:
        store.put(key, value)
    original_capacity = store.bucket_count
    assert original_capacity == 8 and store.load_factor == 0.75
    print(f"확장 전 · 버킷 {original_capacity}개 · 저장 {len(store)}개 · 로드 팩터 {store.load_factor:.3f}")
    key, value = entries[-1]
    store.put(key, value)
    assert store.bucket_count == original_capacity * 2
    print(f"확장 후 · 버킷 {store.bucket_count}개 · 저장 {len(store)}개 · 로드 팩터 {store.load_factor:.3f}")
    values = []
    for key, expected in entries:
        actual = store.get(key)
        assert actual == expected
        values.append(f"{key}={actual}")
    print("전체 조회 · " + ", ".join(values))


def check_heap() -> None:
    """Push five priority-value pairs and pop them all in ascending order."""
    entries = ((7, "분류"), (3, "정리"), (12, "공유"), (1, "확인"), (5, "검토"))
    heap: MinHeap[str] = MinHeap()
    for priority, value in entries:
        heap.push(priority, value)
    assert heap.peek() == (1, "확인") and len(heap) == 5
    print("삽입 · " + ", ".join(f"{priority}:{value}" for priority, value in entries))
    print(f"최소 확인 · {heap.peek()[0]}:{heap.peek()[1]} · 현재 {len(heap)}개")
    emitted = [heap.pop() for _ in range(len(heap))]
    assert emitted == [(1, "확인"), (3, "정리"), (5, "검토"), (7, "분류"), (12, "공유")]
    print("모두 제거 · " + ", ".join(f"{priority}:{value}" for priority, value in emitted))


def example_tree() -> BinaryTree[str]:
    """Build a small tree whose four traversal orders differ."""
    return BinaryTree(
        BinaryNode(
            "A",
            BinaryNode("B", BinaryNode("D"), BinaryNode("E")),
            BinaryNode("C", right=BinaryNode("F")),
        )
    )


def _shape(node: BinaryNode[int] | None) -> str:
    if node is None:
        return "·"
    if node.left is None and node.right is None:
        return str(node.value)
    return f"{node.value}({_shape(node.left)}, {_shape(node.right)})"


def check_bonuses() -> None:
    """Show array growth, deque endpoints, traversals, and BST shape."""
    array: DynamicArray[str] = DynamicArray()
    array.append("A")
    array.append("B")
    before = array.capacity
    array.append("C")
    assert array.capacity == before * 2
    array[1] = "D"
    removed = array.pop()
    assert list(array) == ["A", "D"] and removed == "C"
    print(f"동적 배열 · 용량 {before} → {array.capacity} · 변경 후 {list(array)} · 제거 {removed}")

    ends: Deque[str] = Deque()
    ends.append("B")
    ends.append_left("A")
    ends.append("C")
    front, rear = ends.pop_left(), ends.pop()
    assert (front, rear, list(ends)) == ("A", "C", ["B"])
    print(f"덱 · 앞에서 {front} 제거 · 뒤에서 {rear} 제거 · 남은 값 {list(ends)}")

    tree = example_tree()
    traversals = (
        ("전위", list(tree.preorder()), ["A", "B", "D", "E", "C", "F"]),
        ("중위", list(tree.inorder()), ["D", "B", "E", "A", "C", "F"]),
        ("후위", list(tree.postorder()), ["D", "E", "B", "F", "C", "A"]),
        ("레벨", list(tree.level_order()), ["A", "B", "C", "D", "E", "F"]),
    )
    for name, actual, wanted in traversals:
        assert actual == wanted
        print(f"{name} 순회 · {' '.join(actual)}")

    for insertion_order in ((1, 2, 3, 4, 5), (3, 2, 5, 1, 4)):
        search_tree = BinarySearchTree()
        for value in insertion_order:
            inserted = search_tree.insert(value)
            assert inserted
        ordered = list(search_tree.inorder())
        assert ordered == [1, 2, 3, 4, 5] and search_tree.search(4)
        print(f"이진 탐색 트리 · 삽입 {insertion_order} · 모양 {_shape(search_tree.root)} · 중위 {ordered}")
        deleted = search_tree.delete(3)
        found = search_tree.search(3)
        assert deleted and not found
        print(f"3 삭제 · 중위 {list(search_tree.inorder())} · 3 존재 {int(found)}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=("cli", "linked-list", "collision", "resize", "heap", "bonuses"))
    case = parser.parse_args().case
    if case == "cli":
        sys.stdout.buffer.write(run_cli(CLI_INPUT))
    elif case == "linked-list":
        check_linked_list()
    elif case == "collision":
        check_collision()
    elif case == "resize":
        check_resize()
    elif case == "heap":
        check_heap()
    else:
        check_bonuses()


if __name__ == "__main__":
    main()
