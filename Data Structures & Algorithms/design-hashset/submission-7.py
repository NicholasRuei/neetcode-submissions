class MyHashSet:
    hashset = []

    def __init__(self):
        self.hashset = [None] * 10001 

    def add(self, key: int) -> None:
        index = self.hash(key)
        add = [key]
        
        if self.hashset[index] == None:
            self.hashset[index] = add
        elif key not in self.hashset[index]:
            self.hashset[index].append(key)


    def remove(self, key: int) -> None:
        index = self.hash(key)

        if self.hashset[index] == None:
            return

        if len(self.hashset[index]) == 1:
            self.hashset[index] = None
        elif len(self.hashset[index]) > 1:
            self.hashset[index].remove(key)


        

    def contains(self, key: int) -> bool:
        index = self.hash(key)
        vals = self.hashset[index]

        if vals is None: 
            return False

        for val in vals:
            if val == key:
                return True
        
        return False


 
    def hash(self, val: int) -> int: 
        res = val + 1289 * 1283
        res = res % 10000
        return res 

        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)