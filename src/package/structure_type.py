class Stack:
    def __init__(self):
        self.elements = []
    def push(self, element):
        self.elements.append(element)
    def pop(self):
        if len(self.elements) == 0:
            raise IndexError("В стеке ничего нет")
        return self.elements.pop()
    def peek(self):
        if len(self.elements) == 0:
            raise IndexError("В стеке ничего нет")
        return self.elements[len(self.elements) - 1]
    def __len__(self):
        return len(self.elements)
    def __bool__(self):
        return len(self.elements) > 0