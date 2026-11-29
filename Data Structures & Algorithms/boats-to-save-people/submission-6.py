class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        l, r = 0, len(people) - 1
        count = 0

        while l <= r:
            limite = limit
            limite -= people[r]
            count += 1
            r -= 1
            
            if people[l] <= limite:
                l += 1
        return count 