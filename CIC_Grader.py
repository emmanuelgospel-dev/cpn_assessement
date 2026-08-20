"""
CLINTONEL INNOVATION CENTER
STUDENT GRADE CALCULATOR

1. Accept the student's name
2. Accept scores for English, Mathematics and Computer Science
3. Calculate the total score
4. Calculate the average score
5. Determine the student's grade

GRADING SYSTEM
70 - 100 = A
60 - 69  = B
50 - 59  = C
45 - 49  = D
40 - 44  = E
0 - 39   = F

6. Display the student's name, total score,
   average score and grade
"""

print("=" * 55)
print("      WELCOME TO CLINTONEL INNOVATION CENTER")
print("             STUDENT GRADE CALCULATOR")
print("=" * 55)

# Accept student's name
student_name = input("\nEnter Student Name: ")

print(f"\nHello, {student_name}! Please enter your scores below.")

# Accept scores
english = float(input("Enter English Score: "))
maths = float(input("Enter Mathematics Score: "))
computer_science = float(input("Enter Computer Science Score: "))

# Calculate total score
total_score = english + maths + computer_science

# Calculate average score
average_score = total_score / 3

# Determine the grade
if average_score >= 70 and average_score <= 100:
    grade = "A"
elif average_score >= 60 and average_score < 70:
    grade = "B"
elif average_score >= 50 and average_score < 60:
    grade = "C"
elif average_score >= 45 and average_score < 50:
    grade = "D"
elif average_score >= 40 and average_score < 45:
    grade = "E"
elif average_score >= 0 and average_score < 40:
    grade = "F"
else:
    grade = "Invalid"

# Display result
print("\n" + "=" * 55)
print("                 STUDENT RESULT")
print("=" * 55)

print(f"Student Name: {student_name}")
print(f"Total Score: {total_score}")
print(f"Average Score: {average_score:.2f}")
print(f"Grade: {grade}")

print("-" * 55)

# Personalized response
if grade == "A":
    print(f"Excellent work, {student_name}! You are doing amazingly well! 🎉")
elif grade == "B":
    print(f"Well done, {student_name}! Great performance. Keep pushing! 👏")
elif grade == "C":
    print(f"Good job, {student_name}! You can still improve with more effort. 💪")
elif grade == "D":
    print(f"{student_name}, you passed, but there is room for improvement.")
elif grade == "E":
    print(f"{student_name}, you need to put in more effort. Don't give up! 💪")
elif grade == "F":
    print(f"Don't give up, {student_name}. Study harder and come back stronger! 📚")
else:
    print(f"Sorry, {student_name}. Please enter valid scores.")

print("=" * 55)
print("Thank you for using the Clintonel Grade Calculator!")
print("=" * 55)