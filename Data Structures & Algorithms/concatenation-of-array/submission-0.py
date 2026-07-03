class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [0] * 2 * n
        for index in range(n):
            ans[index] = nums[index]
            ans[n+index] = nums[index]
        
        return ans 