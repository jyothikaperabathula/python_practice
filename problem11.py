#Find the second largest number in a list
def second_largest(lst):
    largest=lst[0]
    second=None
    for num in lst:
        if num>largest:
            second=largest
            largest=num
        elif num<largest:
            if num>second:
                second=num
    return second
lst=list(map(int,input().split()))
print(second_largest(lst))