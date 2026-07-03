class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        target = len(nums)//2 
        store = {}

        for num in nums:
            if num not in store:
                store[num] = 1
            else:
                store[num] += 1
            
            if store[num] > target:
                return num
        
        return 0
