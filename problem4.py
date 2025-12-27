#Find the maximum number in a list
def max_num(lst):
    max_val=lst[0]
    for i in lst:
        if i>max_val:
            max_val=i
    return max_val
lst=list(map(int, input().split()))
print(max_num(lst))