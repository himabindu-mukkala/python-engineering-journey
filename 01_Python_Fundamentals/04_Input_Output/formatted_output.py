#use comma
#problem - 1
name = input("Enter name: ")
print("Name:", name)

#using string concatenation
#problem - 2
name = input("Enter name: ")
print("My name is " + name)

#use f-string
#problem - 3
name = input("Enter name: ")
print(f"My name is {name}")

#problem - 4
student_name = input("Enter name: ")
age = int(input("Enter age: "))
cgpa = float(input("Enter cgpa: "))
print(f"{'Student Name':<13}: {student_name}")
print(f"{'Age':<13}: {age}")
print(f"{'CGPA':<13}: {cgpa}")

#problem - 5
item = input("Enter item: ")
price = int(input("Enter price: "))
gst = int(input("Enter gst: "))
total = price + gst
print("-----Bill-----")
print("Item :", item)
print("Price :", price)
print("GST :", gst)
print("Total :", total)       

#problem -6
name = input("Enter student name: ")
roll_no = input("Enter roll number: ")

python = int(input("Enter Python marks: "))
dsa = int(input("Enter DSA marks: "))
oop = int(input("Enter OOP marks: "))

total = python + dsa + oop
percentage = (total / 300) * 100

print("\n----- STUDENT REPORT -----")
print("Name       :", name)
print("Roll No    :", roll_no)
print("Python     :", python)
print("DSA        :", dsa)
print("OOP        :", oop)
print("Total      :", total, "/300")
print("Percentage :", round(percentage, 2), "%")

#program - 7
emp_name = input("Enter Employee Name: ")
emp_id = input("Enter Employee ID: ")
basic = float(input("Enter Basic Salary: "))
hra = float(input("Enter HRA: "))
da = float(input("Enter DA: "))
ta = float(input("Enter TA: "))
pf = float(input("Enter PF Deduction: "))
tax = float(input("Enter Tax Deduction: "))

gross_salary = basic + hra + da + ta
total_deductions = pf + tax
net_salary = gross_salary - total_deductions

print("\n" + "=" * 40)
print("           SALARY SLIP")
print("=" * 40)
print("Employee Name :", emp_name)
print("Employee ID   :", emp_id)
print("-" * 40)
print(f"Basic Salary  : {basic:.2f}")
print(f"HRA           : {hra:.2f}")
print(f"DA            : {da:.2f}")
print(f"TA            : {ta:.2f}")
print("-" * 40)
print(f"Gross Salary  : {gross_salary:.2f}")
print(f"PF Deduction  : {pf:.2f}")
print(f"Tax Deduction : {tax:.2f}")
print(f"Total Deduct. : {total_deductions:.2f}")
print("-" * 40)
print(f"Net Salary    : {net_salary:.2f}")
print("=" * 40)
print("      Thank You")
print("=" * 40)

#problem - 8
emp_name = input("Enter employee name: ")
emp_id = input("Enter employee id: ")
emp_designation = input("Enter employee designation: ")
emp_salary = int(input("Enter employee salary: "))
emp_department = input("Enter department: ")
emp_experience = input("Enter experience: ")
emp_ph_no = int(input("Enter phone number: "))
emp_location = input("Enter location: ")
print("\n" + "="  * 40)
print("          EMPLOYEE DETAILS")
print("=" * 40)
print(f"{'Employee Name':<15}: {emp_name}")
print(f"{'Employee ID':<15}: {emp_id}")
print(f"{'Designation':<15}: {emp_designation}")
print(f"{'Department':<15}: {emp_department}")
print(f"{'Salary':<15}: {emp_salary}")
print(f"{'Experience':<15}: {emp_experience}")
print(f"{'Phone Number':<15}: {emp_ph_no}")
print(f"{'Location':<15}: {emp_location}")
print("=" * 40)

#problem - 9
print("ID\tName\t\tDepartment\tSalary")
print("-" * 46)
print("101\tRahul\t\tIT\t\t50000")
print("102\tPriya\t\tHR\t\t45000")
print("103\tArjun\t\tFinance\t\t55000")
print("104\tSneha\t\tSales\t\t48000")

#problem - 10
print("""
********** STUDENT REPORT **********

Name    : M.Himabindu
Roll No : 23K81A7298
Course  : B.Tech
Branch  : AI & DS

Marks:
Python  : 90
Java    : 85
DBMS    : 88

Thank You!
""")