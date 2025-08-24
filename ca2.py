num = int(input("Enter the number: "))
if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print("Is not a Prime number")
            break
    else:
        print("Is a Prime number")
