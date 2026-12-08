class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        stack = []

        for interval in intervals:
            if stack and stack[-1][1] >= interval[0]:
                prev = stack.pop()
                stack.append([prev[0], max(interval[1], prev[1])])
            else:
                stack.append(interval)
        
        return stack