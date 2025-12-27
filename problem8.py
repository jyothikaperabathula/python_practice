#Sum of digits of a number
def sum_of_digits(num):
    sum_of_num=0
    for digit in str(num):
        sum_of_num+=int(digit)
    return sum_of_num
num=int(input())
print(sum_of_digits(num))