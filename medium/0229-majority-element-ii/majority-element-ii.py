class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        m = defaultdict(int)
        for num in nums:
            m[num] += 1
            if len(m) <= 2:
                continue
            
            new_m = defaultdict(int)
            for n,c in m.items():
                if c > 1:
                    new_m[n] = c-1
            m = new_m
            
        res = []
        for n in m:
            if nums.count(n) > len(nums) // 3:
                res.append(n)

        return res
