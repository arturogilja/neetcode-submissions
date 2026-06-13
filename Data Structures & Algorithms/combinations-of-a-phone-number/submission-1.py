class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res = []
        current = []

        letters = {
            '2': 'abc',
            '3': 'def',
            '4': 'ghi',
            '5': 'jkl',
            '6': 'mno',
            '7': 'pqrs',
            '8': 'tuv',
            '9': 'wxyz'
        }

        def backtrack(i):
            if i == len(digits):
                res.append(''.join(current))
                return
            
            for letter in letters[digits[i]]:
                current.append(letter)
                backtrack(i + 1)
                current.pop()

        if digits:
            backtrack(0)

        return res