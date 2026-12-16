class Solution:
    def twoSum(self, numbers: List[int], target: int, start: int, end: int) -> List[List[int]]:
        pairs = []
        left, right = start, end
        
        while left < right:
            curr_sum = numbers[left] + numbers[right]
            if curr_sum == target:
                pairs.append([-target, numbers[left], numbers[right]])
                left += 1
                right -= 1
                while left < right and numbers[left] == numbers[left - 1]:
                    left += 1
                while left < right and numbers[right] == numbers[right + 1]:
                    right -= 1
            elif curr_sum < target:
                left += 1
            else:
                right -= 1
                
        return pairs
    
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        end = len(nums) - 1
        results = []

        for i in range(len(nums)):
            if nums[i] > 0:
                break
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            target = -nums[i]
            results.extend(self.twoSum(nums, target, i + 1, end))
        return results
            
