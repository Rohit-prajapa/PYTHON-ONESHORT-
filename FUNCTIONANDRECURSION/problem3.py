def sum(n):
    if(n==1):
        return 1
    return n+sum(n-1)

n=int(input("Enter the Number: "))

print("the sum of the N natural Number is :",sum(n))