class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False
        
        length = len(s)
        map_s = {}
        map_t = {}

        for i in range(length):
            char_s = s[i]
            char_t = t[i]
            map_s[char_s] = map_s.get(char_s, 0) + 1
            map_t[char_t] = map_t.get(char_t, 0) + 1

        return map_s == map_t


        