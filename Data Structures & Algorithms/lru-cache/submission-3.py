class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = self.next = None # DLL


class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {} # key->node
        self.capacity = capacity

        # left = LRU, right = MRU
        self.left, self.right = Node(0,0), Node(0,0)
        self.left.next = self.right
        self.right.prev = self.left
    
    def remove(self, node): # from list
        prv, nxt = node.prev, node.next
        prv.next = nxt
        nxt.prev = prv

    def insert(self, node): # at right
        prv, nxt = self.right.prev, self.right
        prv.next = nxt.prev = node
        node.next = nxt
        node.prev = prv

    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].value
        return -1
        # for i in range(len(self.cache)):
        #     if key == self.cache[i][0]:
        #         tmp = self.cache.pop(i)
        #         self.cache.append(tmp)
        #         return tmp[1]
        # return -1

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

        # for i in range(len(self.cache)):
        #     if key == self.cache[i][0]:
        #         tmp = self.cache.pop(i)
        #         tmp[1] = value
        #         self.cache.append(tmp)
        #         return
            
        # if len(self.cache) == self.capacity:
        #     self.cache.pop(0)

        # self.cache.append([key, value])

