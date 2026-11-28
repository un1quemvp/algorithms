# Group strings by their 26-letter frequency tuples.
# Time: O(n * (k + 1)), Space: O(n) excluding output.
# n = number of strings, k = maximum string length.

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = {}
        for s in strs:
            counts = [0]*26
            for ch in s:
                counts[ord(ch) - ord('a')] += 1
            key = tuple(counts)
            if key not in groups:
                groups[key] = []
            groups[key].append(s)
        return list(groups.values())
