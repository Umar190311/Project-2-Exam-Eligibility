import datetime

# Step 1: Take input from user
name = input("Enter your name: ")
attendance = float(input("Enter your attendance percentage: "))
marks = float(input("Enter your average marks: "))
age = int(input("Enter your age: "))

# Step 2: Get current date & time
current_time = datetime.datetime.now()

print("\n--- Exam Eligibility Report ---")
print("Student Name:", name)
print("Checked on:", current_time.strftime("%Y-%m-%d %H:%M:%S"))

# Step 3: Apply conditions
if attendance < 75:
    print("❌ You are NOT eligible because your attendance is less than 75%.")
elif marks < 40:
    print("❌ You are NOT eligible because your marks are below 40%.")
elif age < 10:
    print("❌ You are NOT eligible because you are too young.")
else:
    print("✅ Congratulations! You are eligible to sit for the exam.")
