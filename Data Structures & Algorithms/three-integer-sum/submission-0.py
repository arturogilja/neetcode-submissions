class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # [ -4, -1, -1, 0, 1, 2 ]
        nums.sort()
        result = []
        for i, num in enumerate(nums):
            if i > 0 and num == nums[i-1]: 
                continue

            l, r = i + 1, len(nums) - 1
            while l < r:
                current_sum = num + nums[l] + nums[r]
                if current_sum == 0:
                    result.append([num, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while nums[l] == nums[l-1] and l < r:
                        l+=1
                if current_sum < 0:
                    l += 1
                if current_sum > 0:
                    r -= 1

        return result