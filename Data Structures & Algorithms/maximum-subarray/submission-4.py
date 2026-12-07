'''
Kadane = a ogni posizione, scelgo se estendere il sottoarray precedente o
iniziarne uno nuovo,mantenendo il miglior risultato che termina qui.
'''







class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        massimo = float('-inf')
        somma = 0

        for num in nums:
            somma += num
            massimo = max(somma, massimo)

            if somma < 0:
                somma = 0

        return massimo






















'''
VERSIONE + CLEAN

5. Perché è Dynamic Programming?

Lo stato è:
dp[i] = massima somma di un sottoarray che finisce in i

La ricorrenza è:
dp[i]=\max(nums[i],dp[i-1]+nums[i])


def maxSubArray(nums):
    cur = nums[0]
    res = nums[0]

    for num in nums[1:]:
        cur = max(num, cur + num)
        res = max(res, cur)

    return res


Tempo: O(n), un solo passaggio.
Spazio: O(1), solo due variabili.
'''
