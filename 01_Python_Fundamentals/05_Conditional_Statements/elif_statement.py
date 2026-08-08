#problem - 1
marks = int(input("Enter marks: "))
if marks >= 90 and  marks <= 100:
    print("Grade A")
elif marks >= 75 and marks <= 89:
    print("Grade B")
elif marks >= 60 and marks <= 74:
    print("Grade C")
elif marks >= 35 and marks <= 59:
    print("Grade D")
else:
    print("Fail")
    
#problem - 2
month_num = int(input("Enter month number: "))
if month_num == 1:
    print("January")
elif month_num == 2:
    print("February") 
elif month_num == 3:
    print("March")   
elif month_num == 4:
    print("April")
elif month_num == 5:
    print("May")
elif month_num == 6:
    print("June")
elif month_num == 7:
    print("July")
elif month_num == 8:
    print("August")
elif month_num == 9:
    print("September")
elif month_num == 10:
    print("October")
elif month_num == 11:
    print("November")
elif month_num == 12:
    print("December")
else:
    print("Invalid Month Number")
    
#problem - 3
num = int(input("Enter a number: "))
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")
    
#problem - 4
age = int(input("Enter age: "))
if age >= 0 and age <= 12:
    print("Child")
elif age >= 13 and age <= 19:
    print("Teenager")
elif age >= 20 and age <= 59:
    print("Adult")
else:
    print("Senior Citizen")
    
#problem - 5
percentage = int(input("Enter percentage(%): "))
if percentage >= 90 and  percentage <= 100:
    print("Distinction")
elif percentage >= 75 and percentage <= 89:
    print("First Class")
elif percentage >= 60 and percentage <= 74:
    print("Second Class")
elif percentage >= 35 and percentage <= 59:
    print("Pass")
else:
    print("Fail")
    
#problem - 6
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
    print("Division =", first_num / second_num)
else:
    print("Invalid Operator")
    
#problem - 7
color = input("Enter traffic signal color: ").lower()
if color == "Red":
    print(color, "-> Stop")
elif color == "Yellow":
    print(color, "-> Ready")
elif color == "Green":
    print(color, "-> Go")
else:
    print("Invalid color")
    
#problem - 8
day_num = int(input("Enter day number: "))
if day_num == 1:
    print(day_num, "-> Monday")
if day_num == 2:
    print(day_num, "-> Tuesday")
if day_num == 3:
    print(day_num, "-> Wednesday")
if day_num == 4:
    print(day_num, "-> Thursday")
if day_num == 5:
    print(day_num, "-> Friday")
if day_num == 6:
    print(day_num, "-> Saturday")
if day_num == 7:
    print(day_num, "-> Sunday")
else:
    print("Invalid day number")
    
#problem - 9
marks = int(input("Enter your marks: "))
if marks >= 90:
    print("Full Scholarship")
elif marks >= 75:
    print("Half Scholarship")
elif marks >= 60:
    print("Quarter Scholarship")
else:
    print("No Scholarship")
    
#problem - 10
weather = input("Enter the weather (Sunny/Rainy/Cloudy/Windy): ")
if weather == "Sunny":
    print("Advice: Wear sunglasses and drink plenty of water.")
elif weather == "Rainy":
    print("Advice: Carry an umbrella or raincoat.")
elif weather == "Cloudy":
    print("Advice: It may rain later, so be prepared.")
elif weather == "Windy":
    print("Advice: Wear a jacket and be careful outdoors.")
else:
    print("Advice: Weather condition not recognized.")
    
