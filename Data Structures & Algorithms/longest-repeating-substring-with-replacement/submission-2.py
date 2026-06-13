from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counter = defaultdict(int)
        l = 0
        max_freq = 0
        res = 0

        for r in range(len(s)):
            counter[s[r]] += 1
            max_freq = max(max_freq, counter[s[r]])

            # If the number of characters to replace exceeds k, shrink the window
            if (r - l + 1) - max_freq > k:
                counter[s[l]] -= 1
                l += 1

            res = max(res, r - l + 1)

        return res
            