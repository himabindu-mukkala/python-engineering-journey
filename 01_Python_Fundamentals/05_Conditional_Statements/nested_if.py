#problem - 1
age = int(input("Enter your age: "))
citizen = input("Are you Citizen ? (yes/no): ").lower()

if age >= 18:
    if citizen == "yes":
        print("You are eligible to Vote.")
    else:
        print("You are not Citizen.")
else:
    print("You are not eligible to Vote.")
    
#problem - 2
pin = 1234
balance = 10000
entered_pin = int(input("Enter ATM PIN: "))

if entered_pin == pin:
    print("Correct PIN")
    amount = int(input("Enter withdrawal amount: "))
    if amount <= balance:
        balance = balance - amount
        print("Sufficient Balance Available.")
        print("Withdrawal Successful")
        print("Remaining Balance:", balance)
    else:
        print("Insufficient Balance.")
else:
    print("Incorrect PIN")
    
#problem - 3
education = "12th passed"
your_edu = input("Enter your Education (with passed/not passed): ").lower()

if your_edu == education:
    Entrance_qualified = input("Enter Entrance Qualification (Yes/No): ").lower()
    if Entrance_qualified == "yes":
        print("Admission Granted")
    else:
        print("Admission Cancelled")
else:
    print("Unmatched Education Criteria")
    
#problem - 4
education = "degree"
your_edu = input("Enter your education qualification: ").lower()

if your_edu == education:
    skills_availability = input("Do you have Skills (Yes/ No): ").lower()
    if skills_availability == "yes":
        print("You are Selected")
    else:
        print("You are not Selected")
else:
    print("Not Matched Education Criteria")
    
# problem - 5
age = int(input("Enter your age: "))

if age >= 18:
    driving_test = input("Passed Driving Test ? (yes/no): ").lower()
    if driving_test == "yes":
        print("Licence Issued.")
    else:
        print("Licence not Issued.")
else:
    print("Age criteria did not match.")
    
#problem - 6
salary = 40000
your_salary = int(input("Enter your salary: "))

if your_salary >= salary:
    cibil = int(input("Enter your CIBIL: "))
    if cibil >= 750:
        print("Loan Approved.")
    else:
        print("Loan Rejected.")
else:
    print("Did not match salary Criteria.")
    
#problem - 7
experience = float(input("Enter your Experience(in yrs): "))

if experience > 5:
    performance = input("Enter your Performance: ").lower()
    if performance == "excellent":
        print("Bonus Awarded.")
    else:
        print("No Bonus.")
else:
    print("Experience Criteria did not match.")
    
#problem - 8
cart = float(input("Enter cart amount: ₹"))

if cart > 500:
    premium_member = input("Are you a Premium Member? (Yes/No): ").lower()
    if premium_member == "yes":
        print("Extra Discount Applied")
    else:
        print("No Extra Discount")
else:
    print("Insufficient Cart amount.")
    
#prolem - 9
theory = input("Theory exam result(yes/no): ").lower()

if theory == "yes":
    practical = input("Practical exam result(yes/no): ").lower()
    if practical == "yes":
        print("Overall Pass")
    else:
        print("Fail") 
else:
    print("Fail")
    
# problem - 10
patient = input("Is the patient an emergency case? (Yes/No): ").lower()
doctor = input("Is the doctor available? (Yes/No): ").lower()

if patient == "yes":
    if doctor == "yes":
        print("Treatment Starts")
    else:
        print("Doctor Not Available")
else:
    print("Normal Checkup")