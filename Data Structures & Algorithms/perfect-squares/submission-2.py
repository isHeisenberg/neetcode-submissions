class Solution:
    def numSquares(self, n: int) -> int:
        squares = []
        i = 1
        while True:
            sq = i**2
            if sq > n:
                break
            squares.append(sq)
            i += 1

        INF = float('inf')
        dp = [INF] * (n + 1)
        dp[0] = 0

        for square in squares:
            for i in range(square, n + 1):
                dp[i] = min(dp[i], 1 + dp[i - square])

        return dp[n]