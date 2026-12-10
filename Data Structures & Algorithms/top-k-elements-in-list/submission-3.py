class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)

        buckets = []
        for _ in range(len(nums) + 1):
            buckets.append([])

        for num, freq in counts.items():
            buckets[freq].append(num)
        
        results = []
        for freq in range(len(buckets) - 1, 0, -1):
            for num in buckets[freq]:
                results.append(num)
                if len(results) == k:
                    return results