class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_count = collections.Counter(t)
        window_count = collections.defaultdict(int)
        matched = 0
        l, r = 0, 0
        res = ''

        for r, char in enumerate(s):
            if char in t_count:
                window_count[char] += 1
                if window_count[char] == t_count[char]:
                    matched += 1

            while matched == len(t_count):
                res = s[l:r+1] if res == '' or (r - l + 1) < len(res) else res

                if s[l] in t_count:
                    window_count[s[l]] -= 1
                    if window_count[s[l]] < t_count[s[l]]:
                        matched -= 1
                
                l += 1

        return res