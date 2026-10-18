from zad_306 import Deque


class Queue_client(Deque):
    def __init__(self):
        super().__init__()
        self._my_test_size = 0
    def enqueue_first(self, val):
        self._my_test_size += 1
        return super().add_first(val)
    def dequeue_first(self):
        self._my_test_size -= 1
        return self.delete_first()
    def enqueue_last(self, val):
        self._my_test_size += 1
        return super().add_last(val)
    def dequeue_last(self):
        self._my_test_size -= 1
        return self.delete_last()
    def __len__(self):
        try:
            return super().__len__()
        except:
            return self._my_test_size


def test_1():
    q = Queue_client()
    for i in range(10):
        print(q)
        q.enqueue_last(i)

    assert len(q) == 10
    assert q.dequeue_first() == 0
    q.enqueue_last(11)
    q.enqueue_last(12)
    q.enqueue_last(13)
    for i in range(1, 10):
        assert q.dequeue_first() == i
    assert q.dequeue_first() == 11
    assert q.dequeue_first() == 12
    assert q.dequeue_first() == 13


def test_2():
    q = Queue_client()
    for i in range(10):
        q.enqueue_last(i)

    assert len(q) == 10
    assert q.dequeue_first() == 0
    q.enqueue_first(11)
    q.enqueue_first(12)
    q.enqueue_first(13)
    for i in range(9, 0, -1):
        assert q.dequeue_last() == i
    assert q.dequeue_first() == 13
    assert q.dequeue_first() == 12
    assert q.dequeue_first() == 11
    for i in range(10):
        q.enqueue_last(i)
