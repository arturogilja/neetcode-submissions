class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        bucket = [[] for i in range(len(nums) + 1)]
        count = {}
        res=[]

        for num in nums:
            count[num] = count.get(num, 0) + 1

        for key in count:
            bucket[count[key]].append(key)
        
        for i in range(len(bucket) - 1, 0, -1):
            for num in bucket[i]:
                res.append(num)
                if len(res) == k:
                    return res

        return result