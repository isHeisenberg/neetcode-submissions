class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        maxlen = 1

        numset = set(nums)

        for num in nums:
            if num-1 in numset:
                continue
             
            l = 1
            while num+1 in numset:
                l += 1
                num = num+1
            
            maxlen = max(maxlen, l)

        return maxlen