# Tempo O(n·2ⁿ): 2ⁿ sottoinsiemi, ognuno copiato con sol.copy() in O(n).
# Spazio O(n) escluso output: profondità ricorsione n+1 (ogni frame ha solo i) + 
#                             una sola sol condivisa (max n elementi).
# Output res: O(n·2ⁿ).
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        sol = []

        def backtrack(i):
            if i >= len(nums):
                res.append(sol.copy())
                return

            sol.append(nums[i])
            backtrack(i+1)
            sol.pop()
            backtrack(i+1)

        backtrack(0)
        return res
