class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj_list = { course: [] for course in range(numCourses) }
        for course, prerequisite in prerequisites:
            adj_list[course].append(prerequisite)

        visiting: set[int] = set()

        def dfs(course):
            if course in visiting:
                return False

            if adj_list[course] == []:
                return True

            visiting.add(course)
            for prerequisite in adj_list[course]:
                if not dfs(prerequisite):
                    return False

            visiting.remove(course)
            adj_list[course] = []
            return True

        for course in range(numCourses):
            if not dfs(course):
                return False

        return True