#Move all zeros to the end of the list
def move_zeros(lst):
    zeros=[]
    non_zeros=[]
    for i in lst:
        if i==0:
            zeros.append(i)
        else:
            non_zeros.append(i)
    return non_zeros+zeros
lst=[0,1,0,2,1,5,7]
print(move_zeros(lst))