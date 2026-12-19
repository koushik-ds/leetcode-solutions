class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        original_total = (n * (n + 1)) // 2
        return original_total - sum(nums)