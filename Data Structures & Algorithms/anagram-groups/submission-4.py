class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) == 1:
            return [strs]
        
        counts = {}

        for word in strs:
            seen = [0] * 26
            for letter in word:
                seen[ord(letter) - ord('a')] += 1
            
            if tuple(seen) in counts:
                counts[tuple(seen)].append(word)
            else:
                counts[tuple(seen)] = [word]

        return list(counts.values())