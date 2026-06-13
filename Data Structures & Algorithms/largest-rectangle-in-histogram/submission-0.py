class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        max_area = 0
        stack = []

        for i, height in enumerate(heights):
            start = i
            while stack and stack[-1][1] > height: # Keep stack in decreasing order
                curr_index, curr_height = stack.pop()
                max_area = max(max_area, curr_height * (i - curr_index))
                start = curr_index
            stack.append((start, height))

        for i, height in stack:
            max_area = max(max_area, height * (n - i))

        return max_area