#problem - 1
#BMI calculator
"""weight = float(input("Enter your weight (in kg): "))
height = float(input("Enter your height (in meters): "))
bmi = weight / (height ** 2)
print("Your BMI is:", round(bmi, 2))
    
#problem - 2
#basic calculator
n1 = int(input("Enter n1 value: "))
n2 = int(input("Enter n2 value: "))
Addition = n1 + n2
subtraction = n1 - n2
Multiplication = n1 * n2
Division = n1 / n2
print("Addition =", Addition)
print("Subraction =", Subtraction)
print("Multiplication =", Multiplication)
print("Division =", Division)

#problem - 3
#Student Details
name = input("Enter name: ")
roll_no = input("Enter Roll No: ")
course = input("Enter course: ")
branch = input("Enter branch: ")
college = input("Enter college name: ")
print("           STUDENT DETAILS")
print("-" * 40)
print(f"{'Name':<10}: {name}")
print(f"{'Roll No':<10}: {roll_no}")
print(f"{'Course':<10}: {course}")
print(f"{'Branch':<10}: {branch}")
print(f"{'College':<10}: {college}")"""

#problem - 4
#age calculator
"""age = int(input("Enter your age: "))
n1 = int(input("Enter n1: "))
n2 = n1 - age
print("You will be", n1,"after", n2, "years")

#problem - 5
#shopping bill
item = input("Enter item: ")
quantity = int(input("Enter Quantity: "))
price = int(input("Enter price: "))
discount_amount = int(input("Enter discount amount(in Rs.):"))
total_price = (price * quantity) - discount_amount
print("\n")
print("        Shopping Bill")
print("-"*30)
print(f"{'Item':<12}: {item}")
print(f"{'Quantity':<12}: {quantity}")
print(f"{'Price':<12}: {price}")
print(f"{'Discount':<12}: {discount_amount}")
print("-" * 30)
print(f"{'Total Price':<12}: {total_price}")
print("-" * 30)
print("\n" + "        Thank you!")
print("=" * 30)"""

#problem - 6
#Electricity Bill
units_consumed = int(input("Enter no of units consumed: "))
unit_price = 1.5
total_bill = unit_price * units_consumed
print("       Electricity Bill")
print("-" * 30)
print(f"{'Units Consumed':<15}: {units_consumed}")
print(f"{'Total Bill':<15}: {total_bill}")
print("-" * 30)

#problem - 7
#currency converter: Rupees to Dollar
rupees = float(input("Enter amount in Rupees (₹): "))
exchange_rate = 87.50  
dollars = rupees / exchange_rate
print("Amount in Dollars ($):", round(dollars, 2))