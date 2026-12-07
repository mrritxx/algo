class Deque:
    """Ставим Аню в конец дека, а Иру в начало и забираем каждую со своего конца.

    >>> queue = Deque()
    >>> queue.add_back("Аня")
    >>> queue.add_front("Ира")
    >>> queue.remove_front()
    'Ира'
    >>> queue.remove_back()
    'Аня'
    """

    def __init__(self):
        self.items = []

    def add_front(self, value):
        self.items.insert(0, value)

    def add_back(self, value):
        self.items.append(value)

    def remove_front(self):
        return self.items.pop(0)

    def remove_back(self):
        return self.items.pop()

    def size(self):
        return len(self.items)
