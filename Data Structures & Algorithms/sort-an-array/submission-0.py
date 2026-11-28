class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        size = len(nums) 
        if len(nums) == 1:
            return nums 

        return self.merge(self.sortArray(nums[:(size//2)]), self.sortArray(nums[(size//2):]))

    def merge(self, left: List[int], right: List[int]) -> List[int]:
        merged_arr = [] 
        i,j = 0,0 
        while i < len(left) and j < len(right):
            if left[i] > right[j]:
                merged_arr.append(right[j])
                j += 1 
            else: 
                merged_arr.append(left[i])
                i += 1
        merged_arr.extend(left[i:])
        merged_arr.extend(right[j:])
        return merged_arr