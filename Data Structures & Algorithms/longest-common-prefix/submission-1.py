class Solution:
    # Brute Force
    # O(n*m) 
    # n = length of the list
    # m = length of the shortest word in the list 
    def longestCommonPrefix(self, strs: List[str]) -> str:
        j = 0
        output = ""
        min_len = len(strs[0])
        min_len_idx = 0

        for index, string in enumerate(strs): 
            if len(string) < min_len:
                min_len = len(string)
                min_len_idx = index 
                

        while j < min_len:
            curr_letter = strs[min_len_idx][j]
            for i in range(len(strs)):
                if curr_letter != strs[i][j]:
                    return output
            j += 1
            output += curr_letter
        
        return output 
                

            




    # bat batter batd batl
        