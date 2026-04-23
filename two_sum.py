nums=[3,2,4]
target=6
l1=[]
for i in range(len(nums)):
    for j in range(i+1,len(nums)):
        if nums[i] +nums[j] == target:
            print(i,j)
    # if nums[i]+nums[i+1] == target:
    #     print(i,i+1)
