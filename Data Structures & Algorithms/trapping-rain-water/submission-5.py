class Solution:
    def trap(self, height: List[int]) -> int:
        prefix, suffix, trapped, maximum = [0]*len(height), [0]*len(height), 0, 0
        for i in range(len(height)):
            maximum = max(maximum, height[i])
            prefix[i] = maximum

        maximum = 0
        for i in range(len(height) - 1, -1, -1):
            maximum = max(maximum, height[i])
            suffix[i] = maximum

        for i in range(len(height)):
            trapped += min(prefix[i], suffix[i]) - height[i]
        return trapped