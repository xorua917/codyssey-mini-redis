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

CLI_NORMAL_LINES = (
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
)
CLI_ERROR_LINES = (
    "LoOkUp",
    "GeT",
    "KeYs *",
)
CLI_NORMAL_INPUT = "\n".join((*CLI_NORMAL_LINES, "quit", ""))
CLI_ERROR_INPUT = "\n".join((*CLI_ERROR_LINES, "quit", ""))
CLI_INPUT = "\n".join((*CLI_NORMAL_LINES, *CLI_ERROR_LINES, "quit", ""))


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
    assert summer.prev is None and summer.next is None
    print(f"제거한 여름 노드 · prev={summer.prev} · next={summer.next}")
    items.move_to_front(autumn)
    show("가을을 맨 앞으로 이동", ["가을", "봄", "겨울"])


def check_collision() -> None:
    """Observe three distinct keys in one bucket before and after deletion."""
    store = HashMap()
    store.put("a", "apple")
    store.put("i", "iris")
    store.put("q", "quartz")
    slot = store.bucket_index("a")
    assert store.bucket_count == 8 and slot == store.bucket_index("i") == store.bucket_index("q")
    assert (store.get("a"), store.get("i"), store.get("q")) == ("apple", "iris", "quartz")
    print(f"버킷 {store.bucket_count}개 · 저장 {len(store)}개")
    for key in ("a", "i", "q"):
        print(f"{key} → 버킷 {store.bucket_index(key)} · 조회 {store.get(key)}")

    def chain() -> list[str]:
        entry = store._buckets[slot]
        keys = []
        while entry is not None:
            keys.append(entry.key)
            entry = entry.next
        return keys

    before = chain()
    assert before == ["q", "i", "a"]
    print("a를 찾는 순서 · " + " → ".join((*before, "일치")))
    deleted = store.delete("a")
    assert deleted and store.get("a") is None and store.get("i") == "iris"
    print(f"a 삭제 후 · 존재 a={int(store.exists('a'))} · i 조회 {store.get('i')}")
    after = chain()
    assert after == ["q", "i"]
    print("삭제 후 체인 · " + " → ".join((*after, "끝")))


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
    before = [store.get(name) for name, _ in entries]
    assert before == [value for _, value in entries[:-1]] + [None]
    print(f"확장 전 · 버킷 {original_capacity}개 · 저장 {len(store)}개 · 로드 팩터 {store.load_factor:.3f}")
    print("확장 전 조회 · " + ", ".join(f"{name}={value}" for (name, _), value in zip(entries, before)))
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
    print(f"삽입 직후 배열 · {heap._items}")
    first = heap.pop()
    print(f"첫 pop {first} 직후 배열 · {heap._items}")
    emitted = [first, *(heap.pop() for _ in range(len(heap)))]
    assert emitted == [(1, "확인"), (3, "정리"), (5, "검토"), (7, "분류"), (12, "공유")]
    print("모두 제거 · " + ", ".join(f"{priority}:{value}" for priority, value in emitted))


def compare_hashes() -> None:
    """Compare the project hash and an order-insensitive sum on the same keys."""
    keys = ("abc", "acb", "bac", "bca", "cab", "cba")
    store = HashMap()
    capacity = store.bucket_count
    current_counts = [0] * capacity
    sum_counts = [0] * capacity
    print(f"버킷 {capacity}개 · 키 {len(keys)}개 · 같은 문자로 만든 순열")
    print("키 · 현재 해시 인덱스 · 코드 포인트 합 인덱스")
    for key in keys:
        store.put(key, key)
        current_slot = store.bucket_index(key)
        sum_slot = sum(ord(character) for character in key) % capacity
        current_counts[current_slot] += 1
        sum_counts[sum_slot] += 1
        print(f"{key} · {current_slot} · {sum_slot}")
    assert store.bucket_count == capacity and all(store.get(key) == key for key in keys)
    results = []
    for label, counts in (("현재 해시", current_counts), ("코드 포인트 합", sum_counts)):
        occupied = sum(length > 0 for length in counts)
        collisions = len(keys) - occupied
        longest = max(counts)
        results.append((occupied, collisions, longest))
        print(f"{label} · 사용 버킷 {occupied}개 · 충돌 {collisions}건 · 최장 체인 {longest}개")
    assert results == [(3, 3, 2), (1, 5, 6)]


def compare_initial_buckets() -> None:
    """Count growth operations and re-linked entries for a fixed input."""
    keys = tuple(f"k{number:02d}" for number in range(1, 14))
    totals = []
    print(f"동일한 키 {len(keys)}개를 순서대로 삽입")
    for initial in (4, 8, 16):
        store = HashMap(bucket_count=initial)
        stages = []
        relinked = 0
        capacity_at_six = 0
        for number, key in enumerate(keys, 1):
            before = store.bucket_count
            store.put(key, key)
            after = store.bucket_count
            if after != before:
                assert after == 2 * before
                stages.append(f"{number}번째 {before}→{after}")
                relinked += len(store)
            if number == 6:
                capacity_at_six = after
        assert all(store.get(key) == key for key in keys)
        totals.append((capacity_at_six, len(stages), relinked))
        print(f"초기 {initial}개 · 6개 저장 시 버킷 {capacity_at_six}개 · 최종 버킷 {store.bucket_count}개")
        print(f"  확장 {len(stages)}회 · 재배치 {relinked}건 · " + ", ".join(stages))
    assert totals == [(8, 3, 24), (8, 2, 20), (16, 1, 13)]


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
    cli_cases = (("cli", CLI_INPUT), ("cli-normal", CLI_NORMAL_INPUT), ("cli-errors", CLI_ERROR_INPUT))
    structure_cases = (
        ("linked-list", check_linked_list),
        ("collision", check_collision),
        ("resize", check_resize),
        ("heap", check_heap),
        ("hash-alternatives", compare_hashes),
        ("bucket-sizing", compare_initial_buckets),
        ("bonuses", check_bonuses),
    )
    parser.add_argument("case", choices=tuple(name for name, _ in (*cli_cases, *structure_cases)))
    case = parser.parse_args().case
    for name, commands in cli_cases:
        if case == name:
            sys.stdout.buffer.write(run_cli(commands))
            return
    for name, check in structure_cases:
        if case == name:
            check()
            return


if __name__ == "__main__":
    main()
