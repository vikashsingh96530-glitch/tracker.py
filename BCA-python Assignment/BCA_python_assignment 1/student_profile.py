#student_profile.py
# Name:vikash singh
# Roll No:2501060151
# Course: BCA
# Semester: 1st
# Subject: Problem Solving with Python
# Assignment: Unit-1 Mini Project
# Title: Student Profile Console App

print("==========================================")
print("\nWelcome to the Student Profile")
print("This tool collects your information")
print("==========================================")

full_name = input("Enter your Full Name: ")
roll_no = input("Enter your Roll Number: ")
program = input("Enter your Program (BCA): ")
university = input("Enter your University Name: ")
city = input("Enter your City: ")
age = int(input("Enter your Age: "))
hobby = input("Enter your Hobby: ")
print("\n--- Operator Demonstration ---")
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print("\nArithmetic Operators:")
print(f"{num1} + {num2} = {num1 + num2}")
print(f"{num1} - {num2} = {num1 - num2}")
print(f"{num1} * {num2} = {num1 * num2}")
print(f"{num1} / {num2} = {num1 / num2}")
print(f"{num1} % {num2} = {num1 % num2}")
print(f"{num1} ** {num2} = {num1 ** num2}")
print(f"{num1} // {num2} = {num1 // num2}")
print("\nAssignment Operators:")
a = num1
a += 5
print(f"num1 += 5 → {a}")
a -= 3
print(f"num1 -= 3 → {a}")
print("\nComparison Operators:")
print(f"{num1} == {num2} → {num1 == num2}")
print(f"{num1} != {num2} → {num1 != num2}")
print(f"{num1} > {num2} → {num1 > num2}")
print(f"{num1} < {num2} → {num1 < num2}")
print("\nLogical Operators:")
print(f"({num1} > 0) and ({num2} > 0) → {(num1 > 0 and num2 > 0)}")
print(f"({num1} > 0) or ({num2} > 0) → {(num1 > 0 or num2 > 0)}")
print(f"not({num1} > {num2}) → {not(num1 > num2)}")
print("\nIdentity Operators:")
x = num1
print(f"x is num1 → {x is num1}")
print(f"x is not num2 → {x is not num2}")
print("\nMembership Operators:")
sample_text = "python programming"
print(f"'p' in '{sample_text}' → {'p' in sample_text}")
print(f"'z' not in '{sample_text}' → {'z' not in sample_text}")
print("\n--- String Operations ---")
print("Uppercase Name:", full_name.upper())
print("Lowercase City:", city.lower())
print("Title Format University:", university.title())
print("Hobby Replace Example:", hobby.replace(" ", "_"))
print("Count of 'a' in name:", full_name.count("a"))
print("\n----------------------------------------")
print("        STUDENT PROFILE SYSTEM")
print("----------------------------------------")
print(f"Name:\t\t {full_name}")
print(f"Roll No:\t {roll_no}")
print(f"Course:\t\t {program}")
print(f"University:\t {university}")
print(f"City:\t\t {city}")
print(f"Age:\t\t {age}")
print(f"Hobby:\t\t {hobby}")
print("----------------------------------------")
print("Welcome to Python Programming !")
print("----------------------------------------\n")
save = input("Do you want to save your profile? (yes/no): ")
if save.lower() == "yes":
    with open("student_profile.txt", "w") as file:
        file.write("----- Student Profile -----\n")
        file.write(f"Name: {full_name}\n")
        file.write(f"Roll No: {roll_no}\n")
        file.write(f"Course: {program}\n")
        file.write(f"University: {university}\n")
        file.write(f"City: {city}\n")
        file.write(f"Age: {age}\n")
        file.write(f"Hobby: {hobby}\n")
    print("Profile saved successfully as student_profile.txt!")
else:
    print("Profile not saved.")