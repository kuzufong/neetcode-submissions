class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen_hash = set()
        for number in nums:
            if number in seen_hash:
                return True
            else:
                seen_hash.add(number)
        return False