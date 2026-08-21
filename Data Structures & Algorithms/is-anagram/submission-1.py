class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count = defaultdict(int)
        for char in s:
            count[char] += 1
        
        for char in t:
            count[char] -= 1

        for key in count:
            if count[key] != 0:
                return False
        
        return True