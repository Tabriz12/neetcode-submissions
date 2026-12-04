class MyHashSet:

    def __init__(self):

        self.hashset = {}
        

    def add(self, key: int) -> None:

        self.hashset[hash(key)] = key



    def remove(self, key: int) -> None:
        if self.contains(key):
            del self.hashset[hash(key)] 
        

    def contains(self, key: int) -> bool:

        return hash(key) in self.hashset.keys() and key == self.hashset[hash(key)]
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)