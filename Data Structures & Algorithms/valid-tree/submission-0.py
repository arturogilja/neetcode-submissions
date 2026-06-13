class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) > (n - 1):
            return False
        
        graph = defaultdict(list)
        for source, dest in edges:
            graph[source].append(dest)
            graph[dest].append(source)

        visited = set()
        
        def dfs(node, parent):
            if node in visited:
                return False

            visited.add(node)
            for neighbor in graph[node]:
                if neighbor == parent:
                    continue

                if not dfs(neighbor, node):
                    return False

            return True
            

        return dfs(0, -1) and len(visited) == n

        