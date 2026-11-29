class Solution:
    def sortColors(self, nums: List[int]) -> None:
        def swap(a, b) -> None: 
            temp = nums[a] 
            nums[a] = nums[b] 
            nums[b] = temp 

        """
        Do not return anything, modify nums in-place instead.
        """
        l = 0
        r = len(nums) - 1 
        idx = 0 

        while (idx <= r):
            if nums[idx] == 0:
                swap(l, idx) 
                l += 1 
                idx += 1 
            elif nums[idx] == 2: 
                swap(r, idx)
                r -= 1
            else: 
                idx += 1 


        