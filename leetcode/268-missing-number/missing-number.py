class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n=len(nums)
        sum_range=0
        sum_arr=0
        for i in range(0,n+1):
            sum_range+=i
        for i in nums:
            sum_arr+=i
        return (sum_range-sum_arr)

        