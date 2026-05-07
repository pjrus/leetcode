class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #Sliding window, two-pointer idea for this.
        #Substrings are consecutive.
        l = 0
        res = 0
        char = set()
        for r in range(len(s)):
            while s[r] in char:
                #We remove all chars up to the char we were meant to remove.
                char.remove(s[l])
                l += 1
            char.add(s[r])
            res = max(res, r-l+1)

        return res
