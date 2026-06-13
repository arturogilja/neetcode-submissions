class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # h -> hours:
        # Range from 1 to max pile
        # Do binary search on the range, while checking if each number will suffice to eat all the piles
        max_pile = max(piles)
        l, r = 1, max_pile
        res = max_pile
        while l <= r:
            k = (l + r) // 2 # -> Eating rate candidate
            total_time = 0
            for pile in piles:
                total_time += math.ceil(float(pile) / k)
    
            if total_time <= h:
                res = k
                r = k - 1
            else:
                l = k + 1

        return res

