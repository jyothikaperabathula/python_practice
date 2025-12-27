#check if a string is plandrome without slicing
def is_palindrome(str):
    rev_str=""
    for ch in str:
        rev_str=ch+rev_str
    if rev_str==str:
        return "palindrome"
    else:
        return "not palindrome"
str=input()
print(is_palindrome(str))
