#Merge two sorted lists into one sorted list
lst1=[10,22,89,29,77]
lst2=[2,4,7,9,6]
lst1.sort()
lst2.sort()
def merged_sort(a,b):
    merged=[]
    i=0
    j=0
    while i<len(a) and j<len(b):
        if a[i]<b[i]:
            merged.append(a[i])
            i+=1
        else:
            merged.append(b[j])
            j+=1
    while i<len(a):
        merged.append(a[i])
        i+=1
    while j<len(b):
        merged.append(b[j])
        j+=1
    return merged
lst=merged_sort(lst1,lst2)
print(lst)