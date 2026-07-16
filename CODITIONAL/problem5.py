marks1=int(input("Enter the 1st Subject marks: "))
marks2=int(input("Enter the 2nd Subject marks: "))
marks3=int(input("Enter the 3rd Subject marks: "))

percentage=((marks1+marks2+marks3)/300)*100
print(percentage)

if(percentage<=40 and marks1>=33 and marks2>=33 and marks3>=33):
    print("Student is fails: ")
else:
    print("Student is pass: ")

