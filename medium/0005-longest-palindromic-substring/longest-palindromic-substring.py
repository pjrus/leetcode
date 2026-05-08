class Solution:
    def longestPalindrome(self, s: str) -> str:
        #dp[i][j] = 1 implies s[i:j+1] is true
        n = len(s)
        dp = [[False]*n for _ in range(n)]

        start = 0
        max_len = 1

        for i in range(n-1,-1,-1):
            #Idea here is to fill ou
            for j in range(i,n):
                if s[i] == s[j] and j-i <= 1:
                    dp[i][j] = True
                elif s[i] == s[j] and dp[i+1][j-1]:
                    dp[i][j] = True
                if dp[i][j] and (j-i+1)>max_len:
                    start = i
                    max_len = j-i+1
        
        return s[start:start+max_len]
