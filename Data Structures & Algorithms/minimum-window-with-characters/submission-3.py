class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = {}
        for ch in t:
            need[ch] = need.get(ch, 0) + 1
        window = {}
        l, have = 0, 0
        shortest = float("inf")
        shortestr, shortestl = 0, 0
        for r in range(len(s)):
            window[s[r]] = window.get(s[r], 0) + 1
            if s[r] in window and s[r] in need:
                if window[s[r]] == need[s[r]]:
                        have += 1
            while have == len(need):
                if r - l + 1 < shortest:
                    shortest = r - l + 1
                    shortestl, shortestr = l, r
                
                window[s[l]] -= 1
                if s[l] in window and s[l] in need:
                    if window[s[l]] < need[s[l]]:
                        have -= 1
                l += 1
        if shortest == float("inf"):
            return ""
        else:
            return s[shortestl:shortestr+1]
            
