"""Verify the required structures, real CLI protocol, and bonus operations."""
import unittest

from binary_search_tree import BinarySearchTree
from binary_tree import BinaryTree
from dynamic_array import DynamicArray
from hash_map import HashMap
from linked_deque import Deque
from linked_list import LinkedList
from min_heap import MinHeap
from tests.evidence import CLI_INPUT, example_tree, run_cli


class LinkedListTests(unittest.TestCase):
    def test_endpoints_reconnect_after_empty_and_singleton_states(self):
        items = LinkedList()
        with self.assertRaises(IndexError):
            items.pop_left()
        with self.assertRaises(IndexError):
            items.pop()
        items.append_left("front")
        items.append("back")
        self.assertEqual(items.pop(), "back")
        self.assertEqual(items.pop_left(), "front")
        self.assertEqual((len(items), list(items), list(reversed(items))), (0, [], []))
        only = items.append("new")
        self.assertIsNone(only.prev)
        self.assertIsNone(only.next)
        items.move_to_front(only)
        self.assertEqual(items.pop(), "new")
        items.append_left("again")
        self.assertEqual(items.pop_left(), "again")

    def test_remove_middle_and_move_same_node_to_front(self):
        items = LinkedList()
        first = items.append("spring")
        middle = items.append("summer")
        autumn = items.append("autumn")
        last = items.append("winter")
        self.assertEqual(items.remove(middle), "summer")
        self.assertIsNone(middle.prev)
        self.assertIsNone(middle.next)
        self.assertEqual(list(items), ["spring", "autumn", "winter"])
        self.assertEqual(list(reversed(items)), ["winter", "autumn", "spring"])
        items.move_to_front(autumn)
        self.assertEqual(list(items), ["autumn", "spring", "winter"])
        self.assertEqual(list(reversed(items)), ["winter", "spring", "autumn"])
        self.assertIs(autumn.next, first)
        self.assertIs(first.prev, autumn)
        self.assertIs(first.next, last)
        self.assertEqual(len(items), 3)

    def test_reject_foreign_and_removed_nodes(self):
        first, second = LinkedList(), LinkedList()
        node = first.append("value")
        with self.assertRaises(ValueError):
            second.move_to_front(node)
        self.assertEqual(first.remove(node), "value")
        with self.assertRaises(ValueError):
            first.remove(node)
        self.assertEqual((len(first), len(second)), (0, 0))


class HashMapTests(unittest.TestCase):
    def test_same_bucket_survives_middle_and_head_deletion(self):
        store = HashMap()
        for name, value in (("a", "first"), ("i", "middle"), ("q", "last")):
            store.put(name, value)
        index = store.bucket_index("a")
        self.assertEqual((store.bucket_index("i"), store.bucket_index("q")), (index, index))
        self.assertEqual((store.get("a"), store.get("i"), store.get("q")), ("first", "middle", "last"))
        self.assertTrue(store.delete("i"))
        self.assertTrue(store.delete("q"))
        self.assertFalse(store.delete("q"))
        self.assertEqual(store.get("a"), "first")
        self.assertEqual((store.bucket_count, len(store)), (8, 1))

    def test_matching_digest_still_uses_the_full_key(self):
        store = HashMap()
        store.put("a", "first")
        store.put("\0a", "second")
        self.assertEqual(store.bucket_index("a"), store.bucket_index("\0a"))
        self.assertEqual((store.get("a"), store.get("\0a")), ("first", "second"))
        self.assertTrue(store.delete("\0a"))
        self.assertEqual(list(store.keys()), ["a"])

    def test_exact_threshold_and_overwrite_do_not_resize(self):
        store = HashMap()
        for number in range(6):
            store.put(str(number), str(number))
        self.assertEqual((len(store), store.bucket_count, store.load_factor), (6, 8, 0.75))
        store.put("0", "")
        self.assertEqual((len(store), store.bucket_count), (6, 8))
        self.assertTrue(store.exists("0"))
        self.assertEqual(store.get("0"), "")
        store.put("6", "new")
        self.assertEqual((len(store), store.bucket_count), (7, 16))
        values = [store.get(str(number)) for number in range(7)]
        self.assertEqual(values, ["", "1", "2", "3", "4", "5", "new"])

    def test_multiple_resizes_preserve_unicode_keys(self):
        store = HashMap(bucket_count=1)
        prefix = "노트-"
        for number in range(100):
            store.put(f"{prefix}{number}", f"값 {number}")
        self.assertEqual(len(store), 100)
        self.assertEqual(store.bucket_count, 256)
        self.assertEqual(sorted(store.keys()), sorted(f"{prefix}{n}" for n in range(100)))
        for number in range(100):
            self.assertEqual(store.get(f"{prefix}{number}"), f"값 {number}")

    def test_empty_and_non_string_values(self):
        store = HashMap()
        self.assertEqual(list(store.keys()), [])
        self.assertIsNone(store.get("miss"))
        self.assertFalse(store.exists("miss"))
        self.assertFalse(store.delete("miss"))
        with self.assertRaises(TypeError):
            store.put("key", 12)
        with self.assertRaises(ValueError):
            HashMap(0)


class HeapTests(unittest.TestCase):
    def test_five_distinct_priorities_and_peek(self):
        heap = MinHeap()
        for priority in (7, -2, 18, 0, 3):
            heap.push(priority, str(priority))
        self.assertEqual(heap.peek(), (-2, "-2"))
        self.assertEqual(len(heap), 5)
        self.assertEqual([heap.pop()[0] for _ in range(5)], [-2, 0, 3, 7, 18])
        self.assertEqual(len(heap), 0)
        with self.assertRaises(IndexError):
            heap.peek()
        with self.assertRaises(IndexError):
            heap.pop()

    def test_equal_priorities_do_not_compare_payloads(self):
        heap = MinHeap()
        first, second = object(), object()
        heap.push(2, first)
        heap.push(2, second)
        heap.push(1, "minimum")
        self.assertEqual(heap.pop(), (1, "minimum"))
        left, right = heap.pop(), heap.pop()
        self.assertEqual((left[0], right[0]), (2, 2))
        self.assertIsNot(left[1], right[1])


class CliTests(unittest.TestCase):
    def output(self, commands: str) -> str:
        return run_cli(commands).decode("utf-8").replace("\r\n", "\n")

    def test_six_commands_and_both_errors_from_entry_point(self):
        expected = (
            "(integer) 0", "(empty array)", "OK", '"Seoul"', "OK", '"Seoul Central"',
            "(integer) 1", "(integer) 0", "OK", '1. "station"\n2. "river"',
            "(integer) 2", "(integer) 1", "(integer) 0", "(nil)", "(integer) 1",
            "(error) ERR unknown command 'LoOkUp'",
            "(error) ERR wrong number of arguments for 'GeT' command",
            "(error) ERR wrong number of arguments for 'KeYs' command",
        )
        expected_stdout = "".join(f"mini-redis> {line}\n" for line in expected) + "mini-redis> "
        self.assertEqual(self.output(CLI_INPUT), expected_stdout)

    def test_arity_errors_for_every_command_preserve_spelling(self):
        commands = ("sEt a", "gEt a b", "dEl", "ExIsTs a b", "dbSize any", "kEys any", "ExIt a")
        replies = tuple(f"(error) ERR wrong number of arguments for '{line.split()[0]}' command" for line in commands)
        received = self.output("\n".join((*commands, "exit", "")))
        self.assertEqual(received, "".join(f"mini-redis> {line}\n" for line in replies) + "mini-redis> ")

    def test_quoted_unicode_empty_string_and_malformed_value(self):
        reply = self.output('SET 도시 "한강 남쪽"\nGET 도시\nSET empty ""\nEXISTS empty\nGET empty\nSET a "x" "y"\nquit\n')
        self.assertEqual(
            reply,
            'mini-redis> OK\nmini-redis> "한강 남쪽"\nmini-redis> OK\nmini-redis> (integer) 1\n'
            'mini-redis> ""\nmini-redis> (error) ERR wrong number of arguments for \'SET\' command\nmini-redis> ',
        )

    def test_exit_aliases_eof_and_plain_backslashes(self):
        for alias in ("EXIT", "QuIt"):
            with self.subTest(alias=alias):
                self.assertEqual(self.output(f"{alias}\nSET ignored value\n"), "mini-redis> ")
        self.assertEqual(self.output(""), "mini-redis> ")
        self.assertEqual(
            self.output('SET token C:\\work\nGET token\n'),
            'mini-redis> OK\nmini-redis> "C:\\\\work"\nmini-redis> ',
        )


class BonusTests(unittest.TestCase):
    def test_dynamic_array_growth_change_and_pop(self):
        array = DynamicArray(capacity=1)
        for value in ("A", "B", "C", "D", "E"):
            array.append(value)
        self.assertEqual((len(array), array.capacity), (5, 8))
        array[-1] = "last"
        self.assertEqual(array[0], "A")
        self.assertEqual(array.pop(), "last")
        self.assertEqual(list(array), ["A", "B", "C", "D"])
        with self.assertRaises(IndexError):
            array[len(array)] = "bad"
        with self.assertRaises(IndexError):
            DynamicArray().pop()

    def test_deque_both_endpoints(self):
        deque = Deque()
        deque.append("middle")
        deque.append_left("left")
        deque.append("right")
        self.assertEqual(tuple(deque), ("left", "middle", "right"))
        self.assertEqual((deque.pop_left(), deque.pop(), deque.pop()), ("left", "right", "middle"))
        self.assertFalse(deque)

    def test_four_binary_tree_traversals_and_empty_tree(self):
        tree = example_tree()
        self.assertEqual(list(tree.preorder()), list("ABDECF"))
        self.assertEqual(list(tree.inorder()), list("DBEACF"))
        self.assertEqual(list(tree.postorder()), list("DEBFCA"))
        self.assertEqual(list(tree.level_order()), list("ABCDEF"))
        empty = BinaryTree()
        self.assertEqual(
            tuple(list(values) for values in (empty.preorder(), empty.inorder(), empty.postorder(), empty.level_order())),
            ([], [], [], []),
        )

    def test_bst_removes_leaf_one_child_and_two_child_root(self):
        tree = BinarySearchTree()
        for key in (5, 3, 10, 8, 9, 2):
            self.assertTrue(tree.insert(key))
        self.assertFalse(tree.insert(8))
        self.assertTrue(tree.delete(5))
        self.assertEqual(list(tree.inorder()), [2, 3, 8, 9, 10])
        self.assertTrue(tree.delete(3))
        self.assertTrue(tree.delete(2))
        self.assertFalse(tree.search(3))
        self.assertTrue(tree.search(9))
        self.assertEqual(list(tree.inorder()), [8, 9, 10])
        self.assertFalse(tree.delete(20))

    def test_bst_shape_depends_on_order_and_traverses_deep_trees(self):
        ascending, balanced = BinarySearchTree(), BinarySearchTree()
        for key in range(1100):
            ascending.insert(key)
        for key in (2, 1, 0, 3, 4):
            balanced.insert(key)
        self.assertEqual(list(ascending.inorder()), list(range(1100)))
        self.assertEqual(list(balanced.inorder()), [0, 1, 2, 3, 4])
        self.assertEqual(next(ascending.preorder()), 0)
        self.assertEqual(next(balanced.preorder()), 2)
        self.assertEqual(len(list(ascending.postorder())), 1100)
