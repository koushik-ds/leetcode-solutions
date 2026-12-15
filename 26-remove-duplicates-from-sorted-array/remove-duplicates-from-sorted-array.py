class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return 1
        i = 0
        j = i+1
        while j < len(nums):
            if nums[j] != nums[i]:
                i+=1
                nums[j],nums[i] = nums[i],nums[j]
            j+=1
        return i+1
        