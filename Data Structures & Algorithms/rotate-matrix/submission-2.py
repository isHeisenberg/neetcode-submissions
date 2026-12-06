class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)

        # trasposta
        for r in range(n):
            for c in range(r, n):
                matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
        
        # colonne spostate
        for r in range(n):
            for c in range(n//2):
                matrix[r][c], matrix[r][n-c-1] = matrix[r][n-c-1], matrix[r][c]
