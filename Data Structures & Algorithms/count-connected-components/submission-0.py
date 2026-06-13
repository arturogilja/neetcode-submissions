class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = collections.defaultdict(list)

        for source, dest in edges:
            graph[source].append(dest)
            graph[dest].append(source)

        visited = set()
        
        def dfs(node):
            if node in visited:
                return

            visited.add(node)
            for neighbor in graph[node]:
                dfs(neighbor)

        count = 0
        for node in range(n):
            if node not in visited:
                count += 1
                dfs(node)

        return count