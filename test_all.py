import unittest

from data.avl_tree import height, insert, to_list
from data.deque import Deque
from data.dynamic_array import Array
from data.hash_table import HashTable
from data.linked_list import LinkedList
from sorting import hash_quick_sort
from sorting.bubble_sort import bubble_sort
from sorting.hash_quick_sort import LRUCache
from sorting.quick_sort import quick_sort


class TestSorts(unittest.TestCase):
    # Пузырьковая сортировка упорядочивает целые и дробные числа и возвращает [] для пустого списка.
    def test_bubble_sort(self):
        self.assertEqual(bubble_sort([3, 2, 1]), [1, 2, 3])
        self.assertEqual(bubble_sort([5, 1, 4, 2, 8]), [1, 2, 4, 5, 8])
        self.assertEqual(bubble_sort([1.9, 1.1]), [1.1, 1.9])
        self.assertEqual(bubble_sort([]), [])

    # Быстрая сортировка ставит числа по возрастанию и оставляет пустой список пустым.
    def test_quick_sort(self):
        self.assertEqual(quick_sort([3, 2, 1]), [1, 2, 3])
        self.assertEqual(quick_sort([5, 1, 4, 2, 8]), [1, 2, 4, 5, 8])
        self.assertEqual(quick_sort([]), [])

    # Проверяем быструю сортировку для списка и модуля хеш-таблицы на длинных наборах чисел.
    def test_quick_sort_long_lists(self):
        ascending = list(range(2000))
        for case, numbers in [
            ("по возрастанию", ascending),
            ("по убыванию", ascending[::-1]),
            ("все равны", [7] * 2000),
            ("максимум в середине", ascending[::2] + ascending[::-2]),
        ]:
            with self.subTest(case=case):
                original = numbers.copy()
                expected = sorted(original)
                self.assertEqual(quick_sort(numbers), expected)
                self.assertEqual(hash_quick_sort.quick_sort(numbers=numbers), expected)
                self.assertEqual(numbers, original)

    # Хеш-сортировка упорядочивает числа, сохраняет повторы и возвращает [] для пустого списка.
    def test_hash_sort(self):
        numbers = [4, -2, 4, 0, -2, 4, 1]
        self.assertEqual(hash_quick_sort.hash_sort(numbers), [-2, -2, 0, 1, 4, 4, 4])
        self.assertEqual(hash_quick_sort.hash_sort([5, 5, 5]), [5, 5, 5])
        self.assertEqual(hash_quick_sort.hash_sort([]), [])

    # Быстрая сортировка из hash_quick_sort возвращает [-3, -1, 0, 2, 2], сохраняя обе двойки.
    def test_quick_sort_in_hash_quick_sort(self):
        self.assertEqual(hash_quick_sort.quick_sort([2, -1, 0, 2, -3]), [-3, -1, 0, 2, 2])

    # Сортируем записи хеш-таблицы по ключам. В самой таблице порядок остаётся прежним.
    def test_quick_sort_hash_table(self):
        table = {3: "три", -1: "минус один", 2: "два"}
        self.assertEqual(
            hash_quick_sort.quick_sort_hash_table(table),
            [(-1, "минус один"), (2, "два"), (3, "три")],
        )
        self.assertEqual(list(table), [3, -1, 2])
        self.assertEqual(hash_quick_sort.quick_sort_hash_table({}), [])


class TestArray(unittest.TestCase):
    # Добавляем 1, 2 и 3 в конец массива. Читаем первый элемент и меняем его с 1 на 10.
    # Удаляем второй элемент (2) и проверяем, что в массиве осталось два числа.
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
    # Добавляем числа в начало и конец дека. Удаляем 1 из начала и 3 из конца — остаётся только 2.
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
    # Добавляем 1, 2 и 3 в конец связного списка. После удаления 2 остаётся [1, 3], а после удаления 1 — [3].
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
    # Вставляем числа в АВЛ-дерево и проверяем, что при обходе получаем их по возрастанию.
    def test_avl_tree(self):
        root = None
        for x in [5, 3, 8, 1, 4]:
            root = insert(root, x)
        self.assertEqual(to_list(root), [1, 3, 4, 5, 8])

    # Вставляем в АВЛ-дерево числа от 1 до 7 по порядку. Высота дерева должна быть 3, а в корне — 4.
    def test_avl_balance(self):
        root = None
        for x in range(1, 8):
            root = insert(root, x)
        self.assertEqual(height(root), 3)
        self.assertEqual(root.value, 4)

    # Вставляем 2, 1 и 1 в АВЛ-дерево. Обе единицы сохраняются, а высота каждой ветви корня равна 1.
    def test_avl_balance_with_duplicates(self):
        root = None
        for value in [2, 1, 1]:
            root = insert(root, value)
        self.assertEqual(to_list(root), [1, 1, 2])
        self.assertEqual(height(root.left), 1)
        self.assertEqual(height(root.right), 1)


class TestHashTable(unittest.TestCase):
    # Ключи 1 и 5 попадают в одну ячейку. Обновляем и удаляем 1, а значение 5 остаётся доступным.
    def test_collisions_updates_and_deletion(self):
        table = HashTable(capacity=4)
        table[1] = "один"
        table[5] = "пять"
        table[1] = "новое значение"
        self.assertEqual(len(table), 2)
        self.assertEqual(table[1], "новое значение")
        del table[1]
        self.assertEqual(len(table), 1)
        self.assertEqual(table[5], "пять")
        with self.assertRaises(KeyError):
            _ = table[1]
        with self.assertRaises(KeyError):
            del table[1]

    # Заполняем хеш-таблицу на одну ячейку. После расширения все пары доступны для сортировки.
    def test_growing_table_retains_items(self):
        table = HashTable(capacity=1)
        for key in ["в", "а", "б", "г", "д"]:
            table[key] = key.upper()
        self.assertEqual(len(table), 5)
        self.assertEqual(
            hash_quick_sort.quick_sort_hash_table(table),
            [("а", "А"), ("б", "Б"), ("в", "В"), ("г", "Г"), ("д", "Д")],
        )


class TestLRUCache(unittest.TestCase):
    # При создании LRU-кеша на 0 или -1 элементов ожидаем ошибку ValueError.
    def test_invalid_capacity(self):
        for capacity in (0, -1):
            with self.subTest(capacity=capacity):
                with self.assertRaises(ValueError):
                    LRUCache(capacity)

    # В LRU-кеше на одно место запись b вытесняет a. После этого чтение a возвращает None, а b — 2.
    def test_capacity_one(self):
        cache = LRUCache(1)
        self.assertIsNone(cache.get("a"))
        cache.put("a", 1)
        self.assertEqual(cache.get("a"), 1)
        cache.put("b", 2)
        self.assertIsNone(cache.get("a"))
        self.assertEqual(cache.get("b"), 2)

    # В LRU-кеше меняем значение ключа a на 10. Когда добавляем c, кеш вытесняет b, а по ключу a возвращает 10.
    def test_updating_key_refreshes_recency(self):
        cache = LRUCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.put("a", 10)
        cache.put("c", 3)
        self.assertIsNone(cache.get("b"))
        self.assertEqual(cache.get("a"), 10)
        self.assertEqual(cache.get("c"), 3)

    # Читаем a и сортируем записи LRU-кеша. При добавлении d в кеше остаётся a, а вытесняется b.
    def test_quick_sort_lru_cache_preserves_eviction_order(self):
        cache = LRUCache(3)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.put("c", 3)
        self.assertEqual(cache.get("a"), 1)
        self.assertEqual(
            hash_quick_sort.quick_sort_lru_cache(cache),
            [("a", 1), ("b", 2), ("c", 3)],
        )
        cache.put("d", 4)
        self.assertIsNone(cache.get("b"))
        self.assertEqual(cache.get("a"), 1)
        self.assertEqual(cache.get("d"), 4)


if __name__ == "__main__":
    unittest.main()

