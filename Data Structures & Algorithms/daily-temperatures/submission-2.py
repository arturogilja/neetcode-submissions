class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        stack = [] # store indices to keep track of values and distances
        result = [0] * n

        for i, temp in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < temp:
                p = stack.pop()
                result[p] = i - p

            stack.append(i)

        return result
            
