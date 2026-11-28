#largest

def largest(nums):
    largest=float("-inf")
    n=len(nums)
    for i in range(0,n):
        largest=max(largest,nums[i])
    return largest
print(largest([1,3,2,3,4,9]))

#second largest

def sec_largest(nums):
    largest=float("-inf")
    s_largest=float("-inf")
    n=len(nums)
    for i in range(0,n):
        largest=max(largest,nums[i])

    for i in range(0,n):
        if nums[i]>s_largest and nums[i]<largest:
            s_largest=nums[i]
    return s_largest
print(sec_largest([1,3,2,3,4,9]))


#optimal code

def sec_lar(nums):
    largest=float("-inf")
    s_largest=float("-inf")
    for i in range(0,len(nums)):
        if nums[i]>largest:
            s_largest=largest
            largest=nums[i]
        elif nums[i]>s_largest and nums[i]<largest:
            s_largest=nums[i]
    return s_largest
print(sec_lar([1,3,2,3,5,6]))
