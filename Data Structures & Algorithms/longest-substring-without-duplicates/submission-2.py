class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        if n <= 1:
            return n

        i, j = 0, 0
        max_length = 0
        char_set = set()
        while j < n:
            while s[j] in char_set:
                char_set.remove(s[i])
                i += 1

            char_set.add(s[j])
            max_length = max(max_length, j - i + 1)
            j += 1
            
        return max_length