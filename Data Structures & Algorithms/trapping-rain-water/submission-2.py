class Solution:
    def trap(self, height: List[int]) -> int:
        curr_max = 0
        prefix = [0] * len(height)
        suffix = [0] * len(height)
        for i in range(0, len(height)):
            prefix[i] = curr_max
            curr_max = max(curr_max, height[i])
        curr_max = 0
        for i in range(len(height) - 1, -1, -1):
            suffix[i] = curr_max
            curr_max = max(curr_max, height[i])
        water = 0
        for i in range(0, len(height)):
            water += max(0, min(prefix[i], suffix[i]) - height[i])
        return water