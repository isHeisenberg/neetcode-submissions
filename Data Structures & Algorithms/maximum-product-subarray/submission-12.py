class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maxprod = 1
        minprod = 1
        res = nums[0]

        for num in nums:
            temp = maxprod*num
            maxprod = max(temp, minprod*num, num)
            minprod = min(temp, minprod*num, num)
            res = max(res, maxprod)

        return res










