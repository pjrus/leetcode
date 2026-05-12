class Solution:
    def romanToInt(self, s: str) -> int:
        mapping = {
            "I":1,
            "V":5,
            "X":10,
            "L":50,
            "C":100,
            "D":500,
            "M":1000
        }
        res = 0

        for i in range(len(s)):
            curr = mapping[s[i]]
            #Smaller value before larger means subtraction (e.g. IV = 4, IX = 9)
            if i+1 < len(s) and curr < mapping[s[i+1]]:
                res -= curr
            else:
                res += curr
        
        return res
