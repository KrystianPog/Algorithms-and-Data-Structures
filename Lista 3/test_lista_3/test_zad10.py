from zad_310 import Queue

class Queue(Queue):
    def __init__(self):
        self._n_for_tests = 0
        super().__init__()

    def enqueue(self, val):
        self._n_for_tests +=1
        return super().enqueue(val)

    def dequeue(self):
        self._n_for_tests -=1
        return super().dequeue()

    def __len__(self):
        return self._n_for_tests


def test_general():
    q = Queue()
    for i in range(10):
        q.enqueue(i)

    assert len(q) == 10
    assert q.dequeue() == 0
    q.enqueue(11)
    q.enqueue(12)
    q.enqueue(13)
    for i in range(1, 10):
        assert q.dequeue() == i
    assert q.dequeue() == 11
    assert q.dequeue() == 12
    assert q.dequeue() == 13
    for i in range(10):
        q.enqueue(i)
        