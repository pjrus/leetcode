class Solution:
    def reverse(self, x: int) -> int:
        if x < 0:
            sign = -1
        else:
            sign = 1
        
        x = abs(x)
        rev = 0
        #Adding the digiit to the reversed number.
        while x != 0:
            digit = x % 10 #We get prev digit
            rev = rev*10 + digit
            x //= 10 #We remove last digit from x.

        rev *= sign

        if rev < -2**31 or rev > 2**31 -1:
            return 0
        
        return rev
