class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        """
            What we are assuming in this approach is that if (prefix[j] - prefix[i]) %k == 0
            then prefix[j] % k == prefix[i]%k
        """
        #Dictionary storing frequency of prefix sum remainders
        #Example: {remainder : count}
        count = {0:1}
        prefix = 0 #This is the current prefix sum
        ans = 0 #This is the answer to the amount of non-empty subarrays

        for num in nums:
            prefix += num #We are incrementing the prefix sum each loop
            rem = prefix % k #Then we find the remainder of the prefix sum

            if rem in count: #If the remainder is already been seen before, then we will 
                #have a non-empty subarray containing that, so we update amount of subarrays containing a sum divisible by k.
                ans += count[rem]

            #
            count[rem] = count.get(rem,0) + 1

        return ans
