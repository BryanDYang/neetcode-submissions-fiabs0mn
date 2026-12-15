class MyHashSet:

    def __init__(self):
        self.set_list = []

    def add(self, key: int) -> None:
        if key not in self.set_list:
            self.set_list.append(key)

    def remove(self, key: int) -> None:
        self.set_list = [val for val in self.set_list if val != key]

    def contains(self, key: int) -> bool:
        res = False

        if key in self.set_list:
            res = True

        return res

# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)