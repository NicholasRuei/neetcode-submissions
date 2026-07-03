class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        store = {}
        ans = []
        for idx, x in enumerate(nums):
            retrieve_from_store = store.get(target - x)
            if retrieve_from_store != None:
                ans.append(retrieve_from_store)
                ans.append(idx)
            store[x] = idx
        return ans
    

        