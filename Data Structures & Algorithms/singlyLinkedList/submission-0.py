class ListNode:
    def __init__(self, *, val, next_node):
        self.val = val
        self.next_node = next_node

class LinkedList:
    def __init__(self):
        self._head: ListNode = None
        self._tail: ListNode = None
        self._size = 0

    def get(self, index: int) -> int:
        if index >= self._size or index < 0:
            return -1
        current = self._head
        for _ in range(index):
            current = current.next_node
        return current.val

    def insertHead(self, val: int) -> None:
        node = ListNode(val=val, next_node=self._head)
        self._head = node
        if not self._tail:
            self._tail = node
        self._size += 1

    def insertTail(self, val: int) -> None:
        node = ListNode(val=val, next_node=None)
        if not self._head:
            self._head = node
            self._tail = node
        else:
            self._tail.next_node = node
            self._tail = node
        self._size += 1

    def remove(self, index: int) -> bool:
        if index < 0 or index >= self._size:
            return False
        current = self._head
        previous = None

        if index == 0:
            self._head = current.next_node
            if self._head is None:
                self._tail = None
        else:
            for _ in range(index):
                previous = current
                current = current.next_node
            previous.next_node = current.next_node
            if current == self._tail:  # Removing the tail node
                self._tail = previous

        self._size -= 1
        return True

    def getValues(self) -> List[int]:
        l = []
        current = self._head
        while current:
            l.append(current.val)
            current = current.next_node
        return l
