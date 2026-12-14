from abc import ABC, abstractmethod
from enum import Enum

class Sorting(ABC):
    @abstractmethod
    def sort(self, arr):
        pass

class BubbleSort(Sorting):
    def sort(self, arr):
        for i in range(len(arr)):
            for j in range(len(arr) - i - 1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
        return arr

class QuickSort(Sorting):
    def sort(self, arr):
        if len(arr) <= 1:
            return arr
        a = arr[0]
        left = []
        right = []
        for i in arr[1:]:
            if i < a:
                left.append(i)
            else:
                right.append(i)
        return self.sort(left) + [a] + self.sort(right)

class Sorter:
    def __init__(self):
        self.strategy = None
    def setStrategy(self, strategy):
        self.strategy = strategy
    def sortarr(self, arr):
        return self.strategy.sort(arr)

sorter = Sorter()
sorter.setStrategy(BubbleSort())
print(sorter.sortarr([5, 3, 8, 4, 2]))
sorter.setStrategy(QuickSort())
print(sorter.sortarr([5, 3, 8, 4, 2]))

class RqType(Enum):
    type1 = 1
    type2 = 2

class Request:
    def __init__(self, type):
        self.type = type
    def getType(self):
        return self.type

class Handler(ABC):
    def __init__(self):
        self.next = None
    def set_next(self, next):
        self.next = next
    @abstractmethod
    def handleRequest(self, request):
        pass

class Handler1(Handler):
    def handleRequest(self, request):
        if request.getType() == RqType.type1:
            print("hndler 1 rq")
        elif self.next != None:
            self.next.handleRequest(request)

class Handler2(Handler):
    def handleRequest(self, request):
        if request.getType() == RqType.type2:
            print("hndler 2 rq")
        elif self.next != None:
            self.next.handleRequest(request)

handler1 = Handler1()
handler2 = Handler2()
handler1.set_next(handler2)
request1 = Request(RqType.type1)
request2 = Request(RqType.type2)
handler1.handleRequest(request1)
handler2.handleRequest(request2)

class Iterator(ABC):
    @abstractmethod
    def has(self):
        pass
    @abstractmethod
    def next(self):
        pass

class arrIterator(Iterator):
    def __init__(self, items):
        self.items = items
        self.pos = 0
    def has(self):
        return self.pos < len(self.items)
    def next(self):
        if self.has():
            item = self.items[self.pos]
            self.pos += 1
            return item
        raise StopIteration

iterator = arrIterator([1, 2, 3, 4, 5])
while iterator.has():
    print(iterator.next())
