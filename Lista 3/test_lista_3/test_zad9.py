from zad_309 import Stack as Stack

class MFStack:
    def __init__(self) -> None:
        self._a = []
        self.s = Stack()

    def push(self, val):
        self._a.append(val)
        self.s.push(val)

    def pop(self):
        expected = self._a.pop()
        actual = self.s.pop()
        assert actual == expected
        return actual

    def top(self):
        expected = self._a[-1]
        actual = self.s.top()
        assert expected == actual
        return actual


def stream():
    i = 0
    while 1:
        yield i
        i += 1


def test_stack_general():
    s = stream()
    stack = MFStack()
    stack.push(next(s))
    stack.top()
    stack.push(next(s))
    stack.push(next(s))
    stack.top()
    stack.push(next(s))
    stack.push(next(s))
    stack.top()
    stack.pop()
    stack.pop()
    stack.top()
    stack.pop()
    stack.pop()
    stack.top()
    stack.pop()
    stack.push(next(s))
    stack.push(next(s))
    stack.top()
    stack.push(next(s))
    stack.pop()
    stack.top()
    stack.pop()
    stack.push(next(s))
    stack.push(next(s))
    stack.top()
    stack.pop()
    stack.top()
    stack.pop()
    stack.pop()
