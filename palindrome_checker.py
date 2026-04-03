# Write a function that checks whether a given string is a
# palindrome — a word or phrase that reads the same backward as forward
# (ignoring capitalization, spaces, and punctuation).

def is_palindrome(user_string_input):
    if user_string_input == user_string_input[::-1]:
        print("True")
    else:
        print("False")

user_input = input("Enter string here: ").upper().strip()
is_palindrome(user_input)