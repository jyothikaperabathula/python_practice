#Check if a list is sorted or not
def check_list_is_sorted(lst):
    if lst==sorted(lst):
        return "sorted"
    return "not sorted"
lst=[1,2,3,4,1,2,9]
print(check_list_is_sorted(lst))

# without builtin method
def check_list_is_sorted(lst):
    for i in range(len(lst)-1):
        if lst[i]>lst[i+1]:
            return "not sorted"
    return "sorted"
lst=[1,2,3,9]
print(check_list_is_sorted(lst))