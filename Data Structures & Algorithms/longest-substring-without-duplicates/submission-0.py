class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        unique = set()
        window_max = 0

        for r in range(len(s)):
            while s[r] in unique:
                unique.remove(s[l])
                l += 1
            unique.add(s[r])

            window_max = max(window_max, r - l + 1)
        return window_max
