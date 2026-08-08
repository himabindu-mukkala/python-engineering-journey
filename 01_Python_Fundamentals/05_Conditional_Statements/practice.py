#problem - 1
#Largest of 3
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a>= b and a>= c:
    print("Largest number =", a)
elif b >= a and b >= c:
    print("Largest number =", b)
else:
    print("Largest number =", c)
    
#problem - 2
#Smallest of three
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a <= b and a <= c:
    print("Smallest number =", a)
elif b <= a and b <= c:
    print("Smallest number =", b)
else:
    print("Smallest number =", c)
    
#problem - 3
#Electricity bill
units_consumed = int(input("Enter no of units consumed: "))
print("    Electricity Bill")
print("=" * 25)
print("Units consumed =", units_consumed)
print("-" * 25)
print()

if units_consumed <= 100:
    bill = units_consumed * 1.5
elif units_consumed <= 200:
    bill = 100 * 1.5 + (units_consumed - 100) * 2.5
elif units_consumed <= 300:
    bill = 100 * 1.5 + (100 * 2.5) + (units_consumed - 200) * 3.5
else:
    bill = (100 * 1.5) + (100  * 2.5) + (100 * 3.5) + ((units_consumed - 300) * 5)
    
print(f"Total Bill = Rs {bill:.2f}")
print("-" * 25)

#problem - 4
#Leap year checker
year = int(input("Enter a year: "))

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print(year, "is a Leap Year")
else:
    print(year, "is not a Leap Year")
    
#problem - 5
#calculator
first_num = int(input("Enter First number: "))
operator = input("Enter the operator(+, -, *, /): ")
second_num = int(input("Enter second number: "))

if operator == "+":
    print("Sum =", first_num + second_num)
    
elif operator == "-":
    print("Subtraction =", first_num - second_num)
    
elif operator == "*":
    print("Multiplication =", first_num * second_num)
    
elif operator == "/":
    if second_num != 0:
        print("Division =", first_num / second_num)
    else:
        print("Division by Zero is not allowed.")
else:
    print("Invalid Operator")
    
#problem - 6
#BMI calculator
weight = float(input("Enter your weight(in kgs): "))
height = float(input("Enter your height(in mts): "))

bmi = weight / (height ** 2)

print("BMI =", round(bmi, 2))

if bmi < 18.5:
    print("Category: Underweight")
    print("Advice: Eat a balanced, nutritious diet and consult a doctor if needed.")
elif bmi < 25:
    print("Category: Normal Weight")
    print("Advice: Keep up your healthy diet and exercise regularly.")
elif bmi < 30:
    print("Category: Overweight")
    print("Advice: Exercise regularly and reduce high-calorie foods.")
else:
    print("Category: Obese")
    print("Advice: Consult a healthcare professional and follow a healthy lifestyle plan.")
    
#problem - 7
#Income tax Calculator
annual_income = float(input("Enter your Annual Income: Rs."))

if annual_income <= 250000:
    income_tax = 0
elif annual_income <= 500000:
    income_tax = annual_income * 0.05
elif annual_income <= 1000000:
    income_tax = annual_income * 0.20
else:
    income_tax = annual_income * 0.30
    
print(f"Income Tax = Rs {income_tax:.2f}")

#problem - 8
# Ticket eligibility & price calculator
age = int(input("Enter your age: "))

if age < 5:
    ticket_price = 0
elif age <= 17:
    ticket_price = 100
elif age <= 59:
    student = input("Are you a Student(yes/no): ").lower()
    if 18 <= age <= 25 and student == "yes":
        ticket_price = 200 - (200 * 0.20)
    else:
        ticket_price = 200
else:
    ticket_price = 120
    
print("Ticket Price = Rs", round(ticket_price, 2))

#problem - 10
#Grade calculator
marks = int(input("Enter your marks: "))

if marks < 0 or marks > 100:
    grade = "Invalid Marks"
elif marks >= 90:
    grade = "A"
elif marks >= 80:
    grade = "B"
elif marks >= 70:
    grade = "C"
elif marks >= 60:
    grade = "D" 
elif marks >= 35:
    grade = "E"
else:
    grade = "Fail"

print("Grade =", grade)         

#problem - 11
# online shopping discount calculator
cart_amount = float(input("Enter your cart amount: "))

if cart_amount >= 500:
    final_amount = cart_amount - (cart_amount * 0.10)
    
    premium_member = input("Are you a Premium Member(yes/no): ").lower()
    
    if premium_member == "yes":
        final_amount *= 0.95
    
else:
    final_amount = cart_amount
    
coupon = input("Is Coupon Available(yes/no): ").lower()

if coupon == "yes":
    final_amount = final_amount - 100

if final_amount < 0:
    final_amount = 0
    
print(f"Final Amount = Rs {final_amount:.2f}")
    
    
        
         

