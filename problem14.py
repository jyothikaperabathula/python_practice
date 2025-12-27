#Find all pairs in a list whose sum equals a target value
def sum_of_pairs(lst,target):
    pairs=[]
    for i in range(len(lst)):
        for j in range(i+1,len(lst)):
            if lst[i]+lst[j]==target:
                pairs.append((lst[i],lst[j]))
    return pairs
lst=[1,2,3,4,5,6]
target=int(input())
print(sum_of_pairs(lst,target))