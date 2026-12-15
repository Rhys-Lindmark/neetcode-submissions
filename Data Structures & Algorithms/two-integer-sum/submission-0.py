class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        saw_to_index = {}
        for i in range(len(nums)):
            want = target - nums[i]
            if want in saw_to_index:
                return [saw_to_index[want], i]
            else:
                saw_to_index[nums[i]] = i
        return None
