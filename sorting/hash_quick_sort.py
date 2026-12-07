from collections import OrderedDict

if __package__:
    from .quick_sort import quick_sort as _quick_sort
else:
    from quick_sort import quick_sort as _quick_sort


class LRUCache:
    def __init__(self, capacity):
        if capacity < 1:
            raise ValueError("Ёмкость кеша должна быть положительной")
        self.capacity = capacity
        self.items = OrderedDict()

    def get(self, key):
        if key not in self.items:
            return None
        self.items.move_to_end(key)
        return self.items[key]

    def put(self, key, value):
        self.items[key] = value
        self.items.move_to_end(key)

        if len(self.items) > self.capacity:
            self.items.popitem(last=False)


def quick_sort(numbers):
    return _quick_sort(numbers)


def quick_sort_hash_table(table):
    keys = quick_sort(list(table))
    return [(key, table[key]) for key in keys]


def quick_sort_lru_cache(cache):
    return quick_sort_hash_table(cache.items)


def hash_sort(numbers):
    counts = {}
    for number in numbers:
        counts[number] = counts.get(number, 0) + 1

    result = []
    for number, count in quick_sort_hash_table(counts):
        result.extend([number] * count)

    return result


if __name__ == "__main__":
    print(hash_sort([4, -2, 4, 1, 0]))

    cache = LRUCache(2)
    cache.put("a", 10)
    cache.put("b", 20)
    print(cache.get("a"))
    cache.put("c", 30)
    print(cache.get("b"))
