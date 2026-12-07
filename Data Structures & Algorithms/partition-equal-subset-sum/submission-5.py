class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        somma = sum(nums)
        if somma % 2 != 0:
            return False

        target = somma // 2

        dp = [False] * (target + 1)
        dp[0] = True

        # non posso riutilizzare elementi
        # quindi vado da fine a inizio
        for num in nums:
            # no if i >= num, ma metto diretto nel for!
            for i in range(target, num-1, -1):
                    dp[i] = dp[i] or dp[i-num]

        return dp[-1]