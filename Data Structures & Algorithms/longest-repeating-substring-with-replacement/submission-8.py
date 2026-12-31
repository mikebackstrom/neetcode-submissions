class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        counts = {}
        maxvalid = 0
        
        for r in range(len(s)):
            counts[s[r]] = counts.get(s[r], 0) + 1
            freq = max(counts.values())
            while (r - l + 1) - (freq) > k:
                counts[s[l]] -= 1
                l += 1
            freq = max(counts.values())
            maxvalid = max(maxvalid, r - l + 1)
        return maxvalid