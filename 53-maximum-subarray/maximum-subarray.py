class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxi = float("-inf")   # best seen so far
        curSum = 0             # sum of current window

        for num in nums:
            curSum += num          # extend window
            maxi = max(maxi, curSum)

            if curSum < 0:         # negative drag - cut here
                curSum = 0

        return maxi

        