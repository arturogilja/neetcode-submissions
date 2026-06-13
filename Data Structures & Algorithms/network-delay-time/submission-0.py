class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = collections.defaultdict(list)
        for source, dest, weight in times:
            graph[source].append((dest, weight))
        
        heap = [(0, k)]
        visited = set()
        min_time = 0

        while heap:
            time, node = heapq.heappop(heap)

            if node in visited:
                continue

            visited.add(node)
            min_time = max(min_time, time)
            for neighbor, weight in graph[node]:
                heapq.heappush(heap, (weight + time, neighbor))

        return min_time if len(visited) == n else -1
            
