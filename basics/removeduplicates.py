#brute force
#return number of unique elements
def rem_duplicates(nums):
    freq_map={}
    for i in range(0,len(nums)):
        freq_map[nums[i]]=0
    j=0
    for k in freq_map:
        nums[j]=k
        j+=1
    return j
print(rem_duplicates([1,1,1,2,3,4,5,6,7,7,7,8]))

#optimal soln using 2 pointer
def remove_dupes(nums):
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
print(remove_dupes([5]))