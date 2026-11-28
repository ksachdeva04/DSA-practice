# 414. Third Maximum Number
# find third distinct max number in array if third doesnt exist return first

def thirdMax(nums) -> int:
        first = second = third = float('-inf')

        for num in nums:

            if num in (first, second, third):
                continue

            if num > first:
                third = second
                second = first
                first = num

            elif num > second:
                third = second
                second = num

            elif num > third:
                third = num

        if third == float('-inf'):
            return first

        return third
print(thirdMax([4,6,3,7,3,7,8,9]))