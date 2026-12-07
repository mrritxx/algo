from collections.abc import MutableMapping


class HashTable(MutableMapping):
    def __init__(self, capacity=8):
        if capacity < 1:
            raise ValueError("Размер хеш-таблицы должен быть положительным")
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _find(self, key):
        bucket = self._buckets[hash(key) % len(self._buckets)]
        for index, (stored_key, _) in enumerate(bucket):
            if stored_key is key or stored_key == key:
                return bucket, index
        return bucket, None

    def __getitem__(self, key):
        bucket, index = self._find(key)
        if index is None:
            raise KeyError(key)
        return bucket[index][1]

    def __setitem__(self, key, value):
        bucket, index = self._find(key)
        if index is not None:
            stored_key, _ = bucket[index]
            bucket[index] = (stored_key, value)
            return

        bucket.append((key, value))
        self._size += 1
        if self._size > len(self._buckets):
            self._grow()

    def __delitem__(self, key):
        bucket, index = self._find(key)
        if index is None:
            raise KeyError(key)
        bucket.pop(index)
        self._size -= 1

    def __iter__(self):
        for bucket in self._buckets:
            for key, _ in bucket:
                yield key

    def __len__(self):
        return self._size

    def _grow(self):
        new_buckets = [[] for _ in range(2 * len(self._buckets))]
        for bucket in self._buckets:
            for key, value in bucket:
                new_buckets[hash(key) % len(new_buckets)].append((key, value))
        self._buckets = new_buckets
