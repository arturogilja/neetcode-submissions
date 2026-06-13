class TimeMap:

    def __init__(self):
        self.hmap = defaultdict(list) # [key]: [(timestamp, value)]

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.hmap[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        values = self.hmap[key]

        # Binary search using timestamp
        l, r = 0, len(values) - 1
        res = ''
        while l <= r:
            mid = (l + r) // 2
            item = values[mid]

            if item[0] <= timestamp:
                res = item[1]
                l = mid + 1
            else:
                r = mid - 1

        return res