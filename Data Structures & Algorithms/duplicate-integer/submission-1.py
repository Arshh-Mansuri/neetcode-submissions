class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        size=len(nums)
        nums=sorted(nums)
        for i in range(0,size-1):
            if nums[i]==nums[i+1]:
                return True
        return False

