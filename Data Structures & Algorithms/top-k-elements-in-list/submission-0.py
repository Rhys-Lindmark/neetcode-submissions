class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        int_to_count = {}
        for num in nums:
            if num in int_to_count:
                int_to_count[num] += 1
            else:
                int_to_count[num] = 1
        sorted_list = sorted(int_to_count, key=int_to_count.get, reverse=True)
        return sorted_list[:k]