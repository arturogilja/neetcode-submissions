class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_product = [0] * len(nums)
        suffix_product = [0] * len(nums)

        for i in range(len(nums)):
            prefix_product[i] = nums[i] * (prefix_product[i - 1] if i > 0 else 1)
        
        for i in range(len(nums) - 1, -1, -1):
            suffix_product[i] = nums[i] * (suffix_product[i + 1] if i < len(nums) - 1  else 1)

        result = []
        for i in range(len(nums)):
            if i == 0: result.append(suffix_product[i + 1])
            elif i == len(nums) - 1: result.append(prefix_product[i - 1])
            else: result.append(prefix_product[i - 1] * suffix_product[i + 1])

        return result