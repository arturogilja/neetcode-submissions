class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        total = len(nums1) + len(nums2)
        half = total // 2

        if len(nums2) < len(nums1):
            nums1, nums2 = nums2, nums1

        l, r = 0, len(nums1)

        while l <= r:
            i = (l + r) // 2
            j = half - i

            # Edge handling for left and right partitions
            a_left = nums1[i - 1] if i > 0 else float('-inf')
            a_right = nums1[i] if i < len(nums1) else float('inf')
            b_left = nums2[j - 1] if j > 0 else float('-inf')
            b_right = nums2[j] if j < len(nums2) else float('inf')

            if a_left <= b_right and b_left <= a_right:
                if total % 2:
                    return min(a_right, b_right)  # Odd case
                return (max(a_left, b_left) + min(a_right, b_right)) / 2  # Even case

            elif a_left > b_right:
                r = i - 1  # Move left
            else:
                l = i + 1  # Move right