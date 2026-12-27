class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        counts = {}

        for word in strs:
            seen = [0] * 26
            for letter in word:
                seen[ord(letter) - ord('a')] += 1
            
            key = tuple(seen)

            if key in counts:
                counts[key].append(word)
            else:
                counts[key] = [word]

        return list(counts.values())