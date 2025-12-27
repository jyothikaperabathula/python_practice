#Check if two strings are anagrams
def is_strings_anagrams(str1,str2):
    len_str1=len(str1)
    len_str2=len(str2)
    if len_str1==len_str2:
        if sorted(str1)==sorted(str2):
            return "anagrams"
    return "not anagrams"
str1=input()
str2=input()
print(is_strings_anagrams(str1,str2))