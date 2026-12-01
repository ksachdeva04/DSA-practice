nums=[1,2,2,3,5,3,2,1]
n=len(nums)
k=int(input("Enter K:"))
k=k%n
nums[:]=nums[n-k:]+nums[:n-k]
for i in nums:
    print(i)
