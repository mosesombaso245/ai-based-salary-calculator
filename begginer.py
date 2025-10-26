# student grade evaluator based on CDACC grading scale
student_score= float(input("enter the student's score"))
  
if student_score >= 80:
            grade = "Distinction"
elif student_score >= 60:
            grade = "Credit"
elif student_score >= 40:
            grade = "Pass"
else:
            grade = "Fail"

print(f"\nStudent Score: {student_score}")
print(f"CDACC Grade: {grade}")
