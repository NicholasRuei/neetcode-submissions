class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {} 
        ans = []
        
        for string in strs:
            frequency = [0] * 26 
            for c in string:
                frequency[ord(c) - ord('a')] += 1
            if str(frequency) in anagrams:
                anagrams[str(frequency)].append(string)
            else: 
                anagrams[str(frequency)] = [string]

        for val in anagrams.values():
            ans.append(val)
        return ans 
                
