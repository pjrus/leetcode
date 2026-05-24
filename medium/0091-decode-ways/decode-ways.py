class Solution:
    def numDecodings(self, s: str) -> int:
        if s[0] == "0":
            return 0
        n = len(s)
        #dp[i] represents the number of ways to decode
        #the substring s[:i]

        #Initialise with:
        #dp[0] = 1 -> empty string has one valid decoding
        #dp[1] = 1 -> first character is already confirmed non-zero
        dp = [0] * (n + 1)
        dp[0] = 1
        dp[1] = 1


        for i in range(2, n + 1):
            ways = 0
            if s[i - 1] != "0":
                ways += dp[i-1]

            two_digit = int(s[i-2:i])
            if 10 <= two_digit <= 26:
                ways += dp[i-2]
            
            #Store total ways for current position
            dp[i] = ways
        return dp[-1]
