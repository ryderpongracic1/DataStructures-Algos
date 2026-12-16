class Node:

    def __init__(self, key=0, value=0):
        self.key, self.value = key, value
        
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}

        self.head = Node()
        self.tail = Node()

        self.head.next = self.tail
        self.tail.prev = self.head
    
    def insert(self, node):
        old_mru = self.head.next

        old_mru.prev = node
        node.next = old_mru

        self.head.next = node
        node.prev = self.head

    def remove(self, node):
        next_ptr, prev_ptr = node.next, node.prev

        next_ptr.prev = prev_ptr
        prev_ptr.next = next_ptr

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        node = self.cache[key]
        self.remove(node)
        self.insert(node)

        return node.value

    def put(self, key: int, value: int) -> None:
        if key not in self.cache:
            self.cache[key] = Node(key)
            self.insert(self.cache[key])
        
        node = self.cache[key]
        node.value = value
        self.remove(node)
        self.insert(node)

        if len(self.cache) > self.capacity:
            lru_node = self.tail.prev
            self.remove(lru_node)
            del self.cache[lru_node.key]


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)