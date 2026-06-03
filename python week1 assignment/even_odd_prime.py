# Input from user
num = int(input("Enter a number: "))

# Even or Odd check
if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

# Prime check
if num > 1:
    is_prime = True
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break

    if is_prime:
        print("Prime Number")
    else:
        print("Not a Prime Number")
else:
    print("Not a Prime Number")
