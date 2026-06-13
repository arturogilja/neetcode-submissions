from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n = len(s1)
        m = len(s2)

        if n > m:
            return False

        s1_count = Counter(s1)
        
        l, r = 0, n - 1
        s2_count = Counter(s2[:n])

        while r < m:
            if s2_count == s1_count:
                return True
            
            s2_count[s2[l]] -= 1
            l += 1
            r += 1
            
            if r < m:
                s2_count[s2[r]] += 1

        return False
