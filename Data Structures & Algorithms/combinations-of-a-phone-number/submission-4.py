class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []

        res = []
        sol = []

        phone = {
        "2": "abc",
        "3": "def",
        "4": "ghi",
        "5": "jkl",
        "6": "mno",
        "7": "pqrs",
        "8": "tuv",
        "9": "wxyz"
        }

        def dfs(i):
            if len(sol) == len(digits):
                res.append(''.join(sol))
                return
            
            letters = phone[digits[i]]
            for j in range(len(letters)):
                sol.append(letters[j])
                dfs(i+1)
                sol.pop()

        dfs(0)
        return res







