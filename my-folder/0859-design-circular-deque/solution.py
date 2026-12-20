class ListNode():
    def __init__(self, val, prev=None, next=None):
        self.val = val
        self.prev = prev
        self.next = next

class MyCircularDeque:

    def __init__(self, k: int):
        self.head = ListNode(0)
        self.tail = ListNode(0)
        self.head.next = self.tail
        self.tail.prev = self.head

        self.size = 0
        self.max_size = k

    def insertFront(self, value: int) -> bool:
        if self.isFull():
            return False
        else:
            new_value = ListNode(value)
            cur_value = self.head.next

            cur_value.prev = new_value
            new_value.prev = self.head
            self.head.next = new_value
            new_value.next = cur_value

            self.size += 1
            return True

    def insertLast(self, value: int) -> bool:
        if self.isFull():
            return False
        else:
            new_value = ListNode(value)
            cur_value = self.tail.prev

            cur_value.next = new_value
            new_value.next = self.tail
            self.tail.prev = new_value
            new_value.prev = cur_value

            self.size += 1
            return True


    def deleteFront(self) -> bool:
        if self.isEmpty():
            return False
        else:
            new_head = self.head.next.next

            self.head.next = new_head
            new_head.prev = self.head

            self.size -= 1
            return True

    def deleteLast(self) -> bool:
        if self.isEmpty():
            return False
        else:
            new_tail = self.tail.prev.prev

            self.tail.prev = new_tail
            new_tail.next = self.tail

            self.size -= 1
            return True

    def getFront(self) -> int:
        if self.isEmpty():
            return -1
        else:
            return self.head.next.val

    def getRear(self) -> int:
        if self.isEmpty():
            return -1
        else: 
            return self.tail.prev.val

    def isEmpty(self) -> bool:
        if self.size == 0:
            return True
        else:
            return False

    def isFull(self) -> bool:
        if self.size == self.max_size:
            return True
        else:
            return False


# Your MyCircularDeque object will be instantiated and called as such:
# obj = MyCircularDeque(k)
# param_1 = obj.insertFront(value)
# param_2 = obj.insertLast(value)
# param_3 = obj.deleteFront()
# param_4 = obj.deleteLast()
# param_5 = obj.getFront()
# param_6 = obj.getRear()
# param_7 = obj.isEmpty()
# param_8 = obj.isFull()
