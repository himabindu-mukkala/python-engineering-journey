#problem - 1
name = input("Enter name: ")
print("Welcome", name)

#problem - 2
age = int(input("Enter age: "))
print("Next year you will be", age + 1)

#problem - 3
n1 = int(input("Enter n1 num: "))
n2 = int(input("Enter n2 num: "))
sum = n1 + n2
print(sum)

#problem - 4
n1 = int(input("Enter n1 num: "))
n2 = int(input("Enter n2 num: "))
print("Addition:", n1+n2)
print("Subtraction:", n1-n2)
print("Multiplication:", n1*n2)
print("Division:", n1/n2)

#problem - 5
radius = int(input("Enter radius: "))
pi = 3.14
area = pi * (radius ** 2)
print("Area of circle =", area)

#problem - 6
length = int(input("Enter length: "))
breadth = int(input("Enter breadth: "))
area = length * breadth
print("Area of rectangle =", area)

#problem - 7
celsius = int(input("Enter temperature in celsius: "))
Fahrenheit = (celsius * 9/5) + 32
print(celsius,"C =", Fahrenheit,"F")

#problem - 8
principal = int(input("Enter principal amount: "))
rate = int(input("Enter rate of interest: "))
time = int(input("Enter time: "))
Simple_interest = (principal * rate * time) / 100
print("Simple Interest =", simple_interest)
print("Total amount =", principal + simple_interest)

#problem - 9
sub1 = int(input("Enter sub1 marks: "))
sub2 = int(input("Enter sub2 marks: "))
sub3 = int(input("Enter sub3 marks: "))
sub4 = int(input("Enter sub4 marks: "))
sub5 = int(input("Enter sub5 marks: "))
total_marks = sub1 + sub2 + sub3 + sub4 + sub5
print("Total marks =", total_marks)

#problem - 10
total_marks_scored = int(input("Enter total marks scored: "))
original_marks = int(input("Enter original marks: "))
percentage = (total_marks_scored / original_marks) * 100
print("Precentage =", percentage,"%")