from src.package.structure_type import Stack


def test_push_and_peek():
    stack = Stack()
    stack.push(1)

    assert stack.peek() == 1


def test_push_multiple():
    stack = Stack()
    stack.push(1)
    stack.push(2)
    stack.push(3)

    assert len(stack) == 3
    assert stack.peek() == 3


def test_pop():
    stack = Stack()
    stack.push(1)
    stack.push(2)

    assert stack.pop() == 2
    assert stack.pop() == 1


def test_len():
    stack = Stack()
    stack.push(1)
    stack.push(2)

    assert len(stack) == 2

    stack.pop()

    assert len(stack) == 1


def test_bool_empty():
    stack = Stack()

    assert not stack.__bool__()


def test_bool_not_empty():
    stack = Stack()
    stack.push(10)

    assert stack.__bool__()


def test_pop_empty():
    stack = Stack()

    try:
        stack.pop()
        assert False
    except IndexError:
        pass


def test_peek_empty():
    stack = Stack()

    try:
        stack.peek()
        assert False
    except IndexError:
        pass