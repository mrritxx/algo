import unittest

from data.avl_tree import height, insert, to_list
from data.deque import Deque
from data.dynamic_array import Array
from data.linked_list import LinkedList
from data.lru_cache import LRUCache
from sorting import hash_quick_sort
from sorting.bubble_sort import bubble_sort
from sorting.quick_sort import quick_sort


class TestSorts(unittest.TestCase):
    # Пузырьковая сортировка упорядочивает числа по возрастанию и возвращает [] для пустого списка.
    def test_bubble_sort(self):
        self.assertEqual(bubble_sort([3, 2, 1]), [1, 2, 3])
        self.assertEqual(bubble_sort([5, 1, 4, 2, 8]), [1, 2, 4, 5, 8])
        self.assertEqual(bubble_sort([]), [])

    # Быстрая сортировка ставит числа по возрастанию и оставляет пустой список пустым.
    def test_quick_sort(self):
        self.assertEqual(quick_sort([3, 2, 1]), [1, 2, 3])
        self.assertEqual(quick_sort([5, 1, 4, 2, 8]), [1, 2, 4, 5, 8])
        self.assertEqual(quick_sort([]), [])

    # Хеш-сортировка упорядочивает числа по возрастанию и сохраняет все повторы −2 и 4.
    def test_hash_sort_preserves_duplicates(self):
        numbers = [4, -2, 4, 0, -2, 4, 1]
        self.assertEqual(hash_quick_sort.hash_sort(numbers), [-2, -2, 0, 1, 4, 4, 4])

    # После хеш-сортировки списки [], [7] и [5, 5, 5] сохраняют исходный вид.
    def test_hash_sort_edge_cases(self):
        for numbers in ([], [7], [5, 5, 5]):
            with self.subTest(numbers=numbers):
                self.assertEqual(hash_quick_sort.hash_sort(numbers), numbers)

    # Быстрая сортировка из hash_quick_sort возвращает [-3, -1, 0, 2, 2], сохраняя обе двойки.
    def test_quick_sort_in_hash_quick_sort(self):
        self.assertEqual(hash_quick_sort.quick_sort([2, -1, 0, 2, -3]), [-3, -1, 0, 2, 2])


class TestArray(unittest.TestCase):
    # Добавляем три числа, читаем и меняем 1 на 10. После удаления числа 2 остаются два элемента.
    def test_array(self):
        a = Array()
        a.add(1)
        a.add(2)
        a.add(3)
        self.assertEqual(a.get(0), 1)
        a.set(0, 10)
        self.assertEqual(a.get(0), 10)
        self.assertEqual(a.remove(1), 2)
        self.assertEqual(a.size(), 2)


class TestDeque(unittest.TestCase):
    # Добавляем числа с обоих концов, удаляем 1 спереди и 3 сзади — остаётся один элемент.
    def test_deque(self):
        d = Deque()
        d.add_back(2)
        d.add_front(1)
        d.add_back(3)
        self.assertEqual(d.size(), 3)
        self.assertEqual(d.remove_front(), 1)
        self.assertEqual(d.remove_back(), 3)
        self.assertEqual(d.size(), 1)


class TestLinkedList(unittest.TestCase):
    # Добавляем 1, 2, 3 по порядку. Удаляем 2 — остаётся [1, 3], затем удаляем 1 — остаётся [3].
    def test_linked_list(self):
        lst = LinkedList()
        lst.add(1)
        lst.add(2)
        lst.add(3)
        self.assertEqual(lst.to_list(), [1, 2, 3])
        lst.remove(2)
        self.assertEqual(lst.to_list(), [1, 3])
        lst.remove(1)
        self.assertEqual(lst.to_list(), [3])


class TestAVLTree(unittest.TestCase):
    # После вставки чисел обход дерева возвращает их по возрастанию.
    def test_avl_tree(self):
        root = None
        for x in [5, 3, 8, 1, 4]:
            root = insert(root, x)
        self.assertEqual(to_list(root), [1, 3, 4, 5, 8])

    # После вставки чисел от 1 до 7 по порядку высота дерева равна 3, а в корне стоит 4.
    def test_avl_balance(self):
        root = None
        for x in range(1, 8):
            root = insert(root, x)
        self.assertEqual(height(root), 3)
        self.assertEqual(root.value, 4)


class TestLRUCache(unittest.TestCase):
    # Создание кеша с ёмкостью 0 или -1 вызывает ошибку ValueError.
    def test_invalid_capacity(self):
        for capacity in (0, -1):
            with self.subTest(capacity=capacity):
                with self.assertRaises(ValueError):
                    LRUCache(capacity)

    # В кеше на одно место запись b вытесняет a. После этого чтение a возвращает None, а b — 2.
    def test_capacity_one(self):
        cache = LRUCache(1)
        self.assertIsNone(cache.get("a"))
        cache.put("a", 1)
        self.assertEqual(cache.get("a"), 1)
        cache.put("b", 2)
        self.assertIsNone(cache.get("a"))
        self.assertEqual(cache.get("b"), 2)

    # После чтения a добавление c вытесняет b. Ключи a и c остаются в кеше.
    def test_get_refreshes_recency(self):
        cache = LRUCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        self.assertEqual(cache.get("a"), 1)
        cache.put("c", 3)
        self.assertIsNone(cache.get("b"))
        self.assertEqual(cache.get("a"), 1)
        self.assertEqual(cache.get("c"), 3)

    # После обновления a до 10 добавление c вытесняет b. По ключу a по-прежнему получаем 10.
    def test_updating_key_refreshes_recency(self):
        cache = LRUCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.put("a", 10)
        cache.put("c", 3)
        self.assertIsNone(cache.get("b"))
        self.assertEqual(cache.get("a"), 10)
        self.assertEqual(cache.get("c"), 3)


if __name__ == "__main__":
    unittest.main()

