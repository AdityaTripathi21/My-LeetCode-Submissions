class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:   # type: ignore
        graph = [[] for _ in range(numCourses)]
        visiting = set()
        visited = set()

        for c, p in prerequisites: 
            graph[p].append(c)  # prereq -> course
        
        
        def dfs(course): # is there a cycle from this node?
            if course in visiting:
                return True
            
            if course in visited:
                return False

            visiting.add(course)
            for c in graph[course]:
                if dfs(c):
                    return True
            visiting.remove(course)
            visited.add(course)
            return False


        for course in range(numCourses):
            if dfs(course):
                return False
        
        return True
        
