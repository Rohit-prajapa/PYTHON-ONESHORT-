a=int(input("Enter the 1st Number: "))
b=int(input("Enter the 2nd Number: "))
c=int(input("Enter the 3rd Number: "))
d=int(input("Enter the 4th  Number: "))

if(a>=b and a>=c and a>=d):
    print(a," is Greater Number")
elif(b>=a and b>=c and b>=d):
    print(b," is Greater Number: ")
elif(c>=a and c>=b and c>=d):
    print(c," is Greater Number: ")
else:
    print(d," is Greater Number: ")