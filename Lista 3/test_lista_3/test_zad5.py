from zad_305 import Queue


class Queue(Queue):
    def __init__(self):
        super().__init__()

    def enqueue(self, e):
        return super().enqueue(e)

    def dequeue(self):
        return super().dequeue()

    def __len__(self):
        return super().__len__()


def test_general():
    q = Queue()
    for i in range(10):
        q.enqueue(i)

    assert len(q) == 10
    assert q.dequeue() == 0
    # print(q.dequeue())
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

