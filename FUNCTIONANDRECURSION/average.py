a=int(input("enter the 1st Number: "))
b=int(input("Enter the 2nd NUmber: "))
c=int(input("Enter the 3rd Number: "))

def avg(a,b,c):
    r=(a+b+c)/3
    return r

f=avg(a,b,c)
print("the average of the Given Number is :",f)