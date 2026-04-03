# Write a function that takes a single string as input and returns that string in reverse order.

def reverse_string(user_string_input):
    reverse_string = user_string_input[::-1]
    return reverse_string

user_input = input("Enter string: ")
result = reverse_string(user_input)
print(f"Reversed string: {result}")