student_name = input("Enter Student Name: ")
age = int(input("Enter age: "))
gender = input("Enter Gender: ")
course = input("Enter Course: ").lower()

#validate age
if age < 16:
    print("Not Eligible")
else: 
#Validate course
    valid_courses = ("python", "java", "data science", "cloud", "devops") 
    if course not in valid_courses:
        print("Invalid course.")
    else:
        print("Student information is valid.")

python_marks = int(input("Enter Python Marks: "))
sql_marks = int(input("Enter SQL Marks: "))
linux_marks = int(input("Enter Linux Marks: "))

if (python_marks < 0 or python_marks > 100) or (sql_marks < 0 or sql_marks > 100) or (linux_marks < 0 or linux_marks > 100):
    print("Invalid Marks")
else:
    total = python_marks + sql_marks + linux_marks
    average = total / 3
    percentage = (total / 300) * 100
    
    print("Total =", total)
    print("Average =", round(average, 2))
    print("Percentage =", round(percentage, 2),"%")

    if (python_marks < 35) or (sql_marks < 35) or (linux_marks < 35):
        result = "Fail"
    else:
        result = "Pass"

        if percentage >= 90:
            grade = "Grade A"
        elif percentage >= 80:
            grade = "Grade B"
        elif percentage >= 70:
            grade = "Grade C"
        elif percentage >= 60:
            grade = "Grade D"
        else:
            grade = "Grade E"
        print("Result =", result)
        print("Grade =", grade)

        annual_income = int(input("Enter Annual Income: "))
        annual_fee = int(input("Enter Annual Course Fee: "))
        
        if (percentage >= 80 and annual_income <= 500000) or percentage >= 90:
            print("Eligible for scholarship.")
            scholarship = "25%"
            discount = annual_fee * 0.25
        else:
            print("Not eligible for Scholarship")
            scholarship = "0%"
            discount = 0
        
        final_fee = annual_fee - discount
        print(f"Discount = Rs {discount:.2f}")
        print(f"Final Fee = Rs {final_fee:.2f}")    
            
print("\n")
print("=" * 40)
print("        STUDENT INFORMATION")
print("=" * 40)
print(f"{'Name':<12}: {student_name}")
print(f"{'Age':<12}: {age}")
print(f"{'Gender':<12}: {gender}")
print(f"{'Course':<12}: {course}")
print("-" * 40)
print(f"{'Python':<12}: {python_marks}")
print(f"{'SQL':<12}: {sql_marks}")
print(f"{'Linux':<12}: {linux_marks}")
print("-" * 40)
print(f"{'Total':<12}: {total}")
print(f"{'Average':<12}: {average:.2f}")
print(f"{'Percentage':<12}: {percentage:.2f}%")
print(f"{'Result':<12}: {result}")
print(f"{'Grade':<12}: {grade}")
print("-" * 40)
print(f"{'Annual Fee':<12}: {annual_fee}")
print(f"{'Scholarship':<12}: {scholarship}")
print(f"{'Discount':<12}: Rs {discount:.2f}")
print(f"{'Final Fee':<12}: Rs {final_fee:.2f}")
print("=" * 40)