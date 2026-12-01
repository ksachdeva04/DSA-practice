class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        if len(nums)==1:
            return 1
        i=0
        for j in range(1,len(nums)):
            if nums[i]==nums[j]:
                continue
            else:
                i+=1
                nums[i],nums[j]=nums[j],nums[i]
        return i+1
        