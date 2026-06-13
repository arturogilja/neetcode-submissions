class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_count = collections.Counter(t)
        window_count = collections.defaultdict(int)
        matched = 0
        l, r = 0, 0
        res_l, res_r = -1, float('inf')

        for r, char in enumerate(s):
            if char in t_count:
                window_count[char] += 1
                if window_count[char] == t_count[char]:
                    matched += 1

            while matched == len(t_count):
                if r - l < res_r - res_l:
                    res_l, res_r = l, r

                if s[l] in t_count:
                    window_count[s[l]] -= 1
                    if window_count[s[l]] < t_count[s[l]]:
                        matched -= 1
                
                l += 1

        return s[res_l:res_r+1] if res_r != float('inf') else ""