# n=int(input("Enter the Number: "))

# for i in range(1,11):
#     print(n*i)

# list=["harry","Soham","Sachin","Rahul"]

# for i in list:
#     if i.startswith('S'):
#         print(i)


# n=int(input("Enter the Number: "))  

# i=1
# while(i<=10):
#     print(n*i)
#     i=i+1

# n=int(input("Enter the Number: "))

# flag=True

# if(n<=1):
#     flag=False

# for i in range(2,n):
#     if(n%i==0):
#         flag=False
#         break

# if(flag):
#     print("it is a Prime Number: ")
# else:
#     print("it is not a prime Number: ")


# n=int(input("Enter the Number: "))

# sum=0
# i=1
# while(i<=n):
#     sum=sum+i
#     i=i+1

# print("The sum of the Given Number is :",sum)


# n=int(input("Enter the  Number: "))
# fact=1
# for i in range(1,n+1):
#     fact=fact*i

# print("The Factorial of the Given Number is :",fact)


# n = int(input("Enter the Number Of Rows: "))

# for i in range(n):
#     print(" " * (n - i - 1) + "*" * (2 * i + 1))

n=int(input("enter the Number of Row: "))

for i in range(1,n+1):
    print(" "*(n-i), end="")
    print("*"*(2*i-1),end="")
    print("")