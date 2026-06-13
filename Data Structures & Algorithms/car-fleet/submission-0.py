class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pairs = [combined for combined in zip(position, speed)] # List[(position, speed)]
        pairs.sort()
        stack = []

        for position, speed in reversed(pairs):
            time = (target - position) / speed # Time it will take to reach dest.
            if not stack:
                stack.append(time)
                continue
            if time <= stack[-1]: # If current element arrives at target before last one, it catches up
                continue
            else:
                stack.append(time)

        return len(stack)