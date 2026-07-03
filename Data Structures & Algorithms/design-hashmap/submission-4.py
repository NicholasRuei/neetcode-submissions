class MyHashMap:
    def __init__(self):
       self.hashmap = [None] * 1001;  

    def put(self, key: int, value: int) -> None:
        index = self.hash(key);

        if self.hashmap[index] is None:
            self.hashmap[index] = Node((key,value), None);
        else: 
            curr = self.hashmap[index];
            self.hashmap[index] = Node((key,value), curr); 


    def get(self, key: int) -> int:
        index = self.hash(key);

        curr = self.hashmap[index];

        result = self.search(curr, key);

        if (result is None):
            return -1; 
        
        return curr.val[1]

    def remove(self, key: int) -> None:
        index = self.hash(key);

        curr = self.hashmap[index];

        result = self.search(curr, key);

        if (result is None):
            return;
        # this means only 1 element 
        elif (result[0] is None):
            self.hashmap[index] = None
        else:
            result[0].nxt = result[1].nxt 
        
        
    def hash(self, val) -> int:
        return (5381 * val + 44) % 1000 

    def search(self, curr, key):
        prev = None 
        while curr is not None:
            if (curr.val[0] == key):
                return (prev, curr);
            else: 
                prev = curr 
                curr = curr.nxt;
        return None 



class Node:
    
    def __init__(self, val, nxt):
        self.val = val;
        self.nxt = nxt; 

        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)