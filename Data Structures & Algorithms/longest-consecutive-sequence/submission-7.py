class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        n = set(nums)
        count = 0
        res = 0
        for num in n:
            count = 1
            if num - 1 not in n:
                while num + 1 in n:
                    count += 1
                    num += 1
                if count > res:
                    res = count
        return res