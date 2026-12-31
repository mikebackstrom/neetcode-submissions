class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        sub = {}
        for ch in s1:
            sub[ch] = sub.get(ch, 0) + 1
        window = {}
        for ch in s2[0:len(s1)]:
            window[ch] = window.get(ch, 0) + 1
        
        l, r = 0, len(s1) - 1
        while r < len(s2):
            if window == sub:
                return True

            r += 1
            if r == len(s2): break
            window[s2[r]] = window.get(s2[r], 0) + 1
            window[s2[l]] -= 1
            if window[s2[l]] == 0: del window[s2[l]]            
            l += 1
            
        return False
