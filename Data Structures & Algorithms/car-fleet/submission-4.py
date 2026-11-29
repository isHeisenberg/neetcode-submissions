class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # t = s/v se sono dietro e impiego meno tempo, stessa fleet
        # (10-4)/2 = 3  
        # 3 8 10 3
        # 0 1 4  7
        
        # [ (7, 3) (4, 3) (1, 8) (0, 10) ]
        cars = [ (pos, (target - pos)/s) for pos, s in zip(position, speed) ]
        cars.sort(reverse=True)

        stack = []

        for car in cars:
            if not stack:
                stack.append(car)
            # (7, 3) ed entre (4, 3)
            elif stack[-1][1] >= car[1]:
                continue
            else:
                stack.append(car)
        return len(stack)