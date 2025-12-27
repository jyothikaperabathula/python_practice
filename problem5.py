#Remove duplicates from a list
#using set
nums=[10,20,25,30,25,67,76,67,89]
unique=list(set(nums))
print(unique)

#another way
def unique_lst(nums):
    nums.sort()
    unique=[]
    for i in nums:
        if i not in unique:
            unique.append(i)
    return unique
nums=[10,29,67,89,29,67,44]
print(unique_lst(nums))