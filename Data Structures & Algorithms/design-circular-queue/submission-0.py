class MyCircularQueue:

    def __init__(self, k: int):
        self.buf = [0] * k
        self.capacity = k
        self.front = 0
        self.size = 0

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False
        insert_idx = (self.front + self.size) % self.capacity
        self.buf[insert_idx] = value
        self.size += 1
        return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return True

    def Front(self) -> int:
        if self.isEmpty():
            return -1
        return self.buf[self.front]

    def Rear(self) -> int:
        if self.isEmpty():
            return -1
        rear_idx = (self.front + self.size - 1) % self.capacity
        return self.buf[rear_idx]

    def isEmpty(self) -> bool:
        return self.size == 0

    def isFull(self) -> bool:
        return self.size == self.capacity