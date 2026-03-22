class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = [0] * 26
        left = 0
        best = 0
        for right in range(len(s)):
            idx = ord(s[right])-ord('A') #We get the position of the char we want 
            count[idx] += 1

            while (right-left+1) - max(count) > k:
                left_idx = ord(s[left]) - ord('A')
                count[left_idx] -= 1
                left += 1
            best = max(best, right-left +1)

        return best
