class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        front = 0
        back = len(nums) - 1
        count = 0

        if front == back:
            return 1 if nums[front] != val else 0

        while front <= back:
            if front == back: 
                if nums[front] != val:
                    count += 1
            else: 
                if nums[back] != val:
                    while front < back and nums[front] != val:
                        front += 1
                        count += 1
                    nums[front] = nums[back]
                    front += 1
                    count += 1
            back -= 1
        
        return count 