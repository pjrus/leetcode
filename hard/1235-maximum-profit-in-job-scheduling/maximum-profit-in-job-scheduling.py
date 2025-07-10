from bisect import bisect_right

class Solution(object):
    def jobScheduling(self, startTime, endTime, profit):
        # Step 1: Combine and sort jobs by end time
        jobs = sorted(zip(startTime, endTime, profit), key=lambda x: x[1])
        n = len(jobs)
        
        # Step 2: Create DP array where dp[i] is max profit till i-th job
        dp = [0] * n
        end_times = [job[1] for job in jobs]
        
        for i in range(n):
            # Profit if we take this job
            incl_profit = jobs[i][2]
            
            # Step 3: Use binary search to find latest job that ends before jobs[i][0]
            idx = bisect_right(end_times, jobs[i][0]) - 1
            if idx != -1:
                incl_profit += dp[idx]
            
            # Step 4: Compare including and excluding this job
            dp[i] = max(dp[i - 1] if i > 0 else 0, incl_profit)
        
        return dp[-1]
