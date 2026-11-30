class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        somma = sum(nums)
        if somma % 2 != 0:
            return False

        target = somma // 2

        dp = [False] * (target+1)
        dp[0] = True

        for num in nums:
            # dalla fine all'inizio, così non riutilizzo lo stesso!
            for s in range(target, num - 1, -1):
                dp[s] = dp[s] or dp[s - num]

        return dp[target]