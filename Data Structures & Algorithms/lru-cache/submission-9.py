class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value

        self.prev = self.next = None


class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {} # keys to nodes
        self.capacity = capacity
        
        self.left, self.right = Node(0, 0), Node(0, 0)
        self.left.next = self.right
        self.right.prev = self.left

    def remove(self, node: Node): # anywhere in the list
        node.prev.next = node.next
        node.next.prev = node.prev

    def insert(self, node: Node): # right
        prv = self.right.prev   # save old last node

        prv.next = node
        self.right.prev = node

        node.next = self.right
        node.prev = prv

    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].value
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
            self.cache[key] = Node(key, value)
            self.insert(self.cache[key])
            return
        
        if len(self.cache) == self.capacity:
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]
        
        self.cache[key] = Node(key, value)
        self.insert(self.cache[key])
