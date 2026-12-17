class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        max_height = 0
        while left < right:
            height = (right - left) * min(heights[left], heights[right])
            if (height > max_height): max_height = height
            if (heights[left] < heights[right]):
                left += 1
            else: 
                right -= 1
        return max_height