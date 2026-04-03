def is_prime(number):
    prime = True
    for i in range (2, number):
        if number % i == 0:
            prime = False
    if prime == True:
        print("True")
    else:
        print("False")

number = int(input("Enter number: "))
is_prime(number)