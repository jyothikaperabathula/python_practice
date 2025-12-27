#Find the count of vowels in a string
vowels='aeiou'
def vowel_count(lst):
    count=0
    for i in lst:
        if i in vowels:
            count+=1
    return count
lst=input()
print(vowel_count(lst))
            

