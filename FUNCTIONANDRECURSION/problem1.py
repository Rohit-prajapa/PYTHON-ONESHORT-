def greater(a,b,c):
    if(a>=b and a>=c):
        print(a," is Greater Number: ")
    elif(b>=a and b>=c):
        print(b," is Greater Number: ")
    else:
        print(c,"is Greater Number: ")

a=int(input("Enter the 1st Number: "))
b=int(input("Enter the 2nd Number: "))
c=int(input("Enter the 3rd Number: "))

greater(a,b,c)