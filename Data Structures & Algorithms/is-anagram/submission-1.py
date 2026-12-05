class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if (len(s) != len(t)):
            return False
        counts = defaultdict(int)
        for c1, c2 in zip(s, t):
            counts[c1] += 1
            counts[c2] -= 1
        for count in counts.values():
            if (count != 0):
                return False
        return True
            
