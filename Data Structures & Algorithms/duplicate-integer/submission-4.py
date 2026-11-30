class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        n = len(nums)-1
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False