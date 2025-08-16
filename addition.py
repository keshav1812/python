
a = int(input("enter number 1:" ))
b = int(input("enter number 2:" ))
multi = a * b
div = a / b
add = a + b
sub = a - b
press = input("what do you want to do? m for multiply, d for divide, v for add, s for subtract: ")
if press == "m":
    print("your ans is", multi )
elif press == "d":
    print("your ans is", div )
elif press == "v":
    print("your ans is", add )
elif press == "s":
    print("your ans is", sub )
else:
    print("invalid input")


