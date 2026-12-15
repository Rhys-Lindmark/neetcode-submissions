class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        already_seen = {}
        for num in nums:
            try:
                already_seen[num]
                return True
            except KeyError:
                already_seen[num] = 1

                
        return False
        

            