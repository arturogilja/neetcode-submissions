class Solution:
    def isPalindrome(self, s: str) -> bool:
        filtered = "".join([ char for char in s.lower() if char in 'abcdefghijklmnopqrstuvwxyz0123456789' ])
    
        l, r = 0, len(filtered) - 1

        while l <= r:
            if filtered[l] != filtered[r]:
                return False
            l += 1
            r -= 1
        
        return True