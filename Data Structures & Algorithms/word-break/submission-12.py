class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo = {}

        def dfs(word):
            if word == "":
                return True
            if word in memo:
                return memo[word]

            for w in wordDict:
                if word.startswith(w):
                    if dfs(word[len(w):]):
                        return True

            memo[word] = False
            return False

        return dfs(s)
