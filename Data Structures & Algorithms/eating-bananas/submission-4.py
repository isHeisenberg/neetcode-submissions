class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)

        def eat(rate):
            counter = 0
            for pile in piles:
                counter += math.ceil(pile / rate)
            return counter <= h

        # F F T T T T T T
        # 1 2 3 4 5 6 7 8
        while l < r:
            mid = (l + r) // 2

            if not eat(mid):
                l = mid + 1
            else:
                r = mid
        
        return l










