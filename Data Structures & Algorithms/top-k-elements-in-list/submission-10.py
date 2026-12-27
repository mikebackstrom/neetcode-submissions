class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        freq = {}

        # add frequencies to hashmap
        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        # add frequencies from hashmap to buckets
        buckets = [[] for i in range(len(nums) + 1)]
        
        for num, frequency in freq.items():
            buckets[frequency].append(num)
        
        # find the k most frequent elements from buckets
        result = []

        for i in range(len(buckets) - 1, -1, -1):
            for num in buckets[i]:
                result.append(num)
                if len(result) == k:
                    break
            if len(result) == k:
                break
        
        return result