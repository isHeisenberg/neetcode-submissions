class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        sol = []

        def backtrack(i, subsetSum):
            if subsetSum == target:
                res.append(sol.copy())
                return
            if i >= len(nums) or subsetSum > target:
                return

            sol.append(nums[i])
            backtrack(i, subsetSum+nums[i])
            sol.pop()
            backtrack(i+1, subsetSum)

        backtrack(0, 0)
        return res