class Solution:
    def reverse(self, nums: list[int], l:int , r: int) -> None:
        while l < r:
            nums[l],nums[r] = nums[r],nums[l]
            l += 1
            r -= 1
    def rotate(self, nums: list[int], k: int) -> None:
        n = len(nums)
        k %=n
        self.reverse(nums, n-k , n-1)
        self.reverse(nums, 0, n-k-1)
        self.reverse(nums,0 , n-1) 

