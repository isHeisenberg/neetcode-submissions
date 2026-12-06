class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1) + len(s2) != len(s3):
            return False

        dp = {}
        # k = i + j     indice per s3
        def dfs(i, j):
            # qui ho finito
            if i == len(s1) and j == len(s2):
                return True
            # riutilizzo un valore già trovato
            if (i, j) in dp:
                return dp[(i, j)]

            # ho una coppia, per vedere se va bene
            # guardo le due coppie che partono da esso se almeno una è True
            if i < len(s1) and s1[i] == s3[i + j] and dfs(i + 1, j):
                return True
            if j < len(s2) and s2[j] == s3[i + j] and dfs(i, j + 1):
                return True
            dp[(i, j)] = False
            return False
        return dfs(0, 0)


# O(m*n): in quanto posso avere max m*n coppie (i,j)
# quindi tutto il resto lo prendo da memo


