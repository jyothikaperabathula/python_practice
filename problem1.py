#reversing a string without slicing
def reverse_string_front(s):
    reversed_string = ""

    for char in s:
        reversed_string = char + reversed_string   # prepend each character

    return reversed_string

s = input("Enter a string: ")
print(reverse_string_front(s))
