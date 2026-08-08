#problem - 1
age = int(input("Enter your age: "))
if age >= 18:
    print("Eligible")
else:
    print("Not Eligible")
    
#problem - 2
marks = int(input("Enter your marks: "))
if marks >= 35:
    print("Pass")
else:
    print("Fail")

#problem - 3
num = int(input("Enter a number: "))
if num%2 == 0:
    print("Even")
else:
    print("Odd")
    
#problem - 4
num = int(input("Enter a number: "))
if num > 0:
    print("Positive")
else:
    print("Negative")
    
#problem - 5
salary = int(input("Enter your salary: "))
if salary >= 30000:
    print("Loan Approved")
else:
    print("Loan Rejected")
    
#problem - 6
password = input("Enter password: ")
if password == "python123":
    print("Access Granted")
else:
    print("Access Denied")
    
#problem - 7
n = int(input("Enter a number: "))
if n%3 == 0:
    print("Divisible by 3")
else:
    print("Not divisible by 3")
    
#problem - 8
age = int(input("Enter your age: "))
if age < 18:
    print("Child")
else:
    print("Adult")
    
#problem - 9
attendence = int(input("Enter your attendence(in %): "))
if attendence > 75:
    print("Allowed for Exam")
else:
    print("Not Allowed")
    
#problem - 10
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if a > b:
    print("Maximum number is:", a)
else:
    print("Maximum number is:", b)