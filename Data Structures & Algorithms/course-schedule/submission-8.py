class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        neighbors = defaultdict(list)
        for a, b in prerequisites:
            neighbors[a].append(b)
        
        visited = set()

        def dfs(course):
            if neighbors[course] == []:
                return True
            elif course in visited:
                return False

            visited.add(course)
            for crs in neighbors[course]:
                if not dfs(crs):
                    return False
            neighbors[course] = []
            return True

        for c in range(numCourses):
            if not dfs(c):
                return False
        return True    








