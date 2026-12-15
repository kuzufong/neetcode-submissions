class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        set_num = set(nums)
        for i in range(len(nums)):
            set_num.add(nums[i])
        max = 0
        for i in range(len(nums)):
            if (nums[i] - 1) not in set_num:
                count = 1
                while (nums[i] + count in set_num):
                    count += 1
                if count > max:
                    max = count
        return max

            
        