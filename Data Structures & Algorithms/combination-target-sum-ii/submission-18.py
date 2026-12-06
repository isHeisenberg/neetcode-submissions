class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        sol = []
        candidates.sort()

        def backtrack(i, somma):
            if somma == target:
                res.append(sol.copy())
                return
            if i >= len(candidates) or somma > target:
                return

            sol.append(candidates[i])
            backtrack(i+1, somma + candidates[i])

            prev = sol.pop()
            while i < len(candidates) and candidates[i] == prev:
                i += 1
            backtrack(i, somma)

        backtrack(0, 0)
        return res

