# 1. Capture Trainee Details
print("--- Python Fundamentals Bootcamp Evaluation ---")
full_name = input("Enter Trainee's Full Name: ")

# 2. Capture Assessment Scores (using float for decimal precision)
syntax_score = float(input("Enter Python Syntax score: "))
problem_solving_score = float(input("Enter Problem Solving score: "))
project_score = float(input("Enter Mini Project score: "))

# 3 & 4. Calculations
total_score = syntax_score + problem_solving_score + project_score
average_score = total_score / 3

# 5. Assign Grade using Conditional Logic
if average_score >= 80:
    grade = "Excellent"
elif average_score >= 70:
    grade = "Very Good"
elif average_score >= 60:
    grade = "Good"
elif average_score >= 50:
    grade = "Fair"
else:
    grade = "Needs Improvement"

# 6. Determine Completion Status
status = "Competent" if average_score >= 50 else "Not Yet Competent"

# 7. Display Professional Training Report
print("\n" + "="*30)
print("       TRAINING REPORT")
print("="*30)
print(f"Trainee Name:      {full_name}")
print("-" * 30)
print(f"Python Syntax:     {syntax_score}")
print(f"Problem Solving:   {problem_solving_score}")
print(f"Mini Project:      {project_score}")
print("-" * 30)
print(f"Total Score:       {total_score:.2 tragediesf}")
print(f"Average Score:     {average_score:.2f}")
print(f"Performance Grade: {grade}")
print(f"Status:            {status}")
print("="*30)