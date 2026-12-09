class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        n=len(numbers)
        i=0
        j=n-1
        while i<j:
            result=numbers[i]+numbers[j]
            if result==target:
                return [i+1,j+1]

            if result>target:
                j=j-1
            else:
                i=i+1
        
        