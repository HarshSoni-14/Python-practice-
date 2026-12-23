"""
Problem: Class Topper & Above-Average Finder
Take names and marks of 5 students as input and store them in two separate lists (names and marks).
1. Calculate and print the class average marks.
2. Find and print the topper's name and marks.
3. Print the names of all students who scored above the class average.
Known Limitations:
1. Tie-breaking: If multiple students score the same highest marks, 
only the first student is displayed (due to marks.index()).
2. Input Validation: Entering non-numeric text for marks will raise a ValueError and crash the program.
3. Fixed Size: Hardcoded for exactly 5 students; does not support dynamic class sizes.
4. Marks Range: Does not restrict negative numbers or marks above 100.
"""

names = []
marks = []

for i in range(5):
    student_name = input(f"Enter student {i + 1}'s name: ")
    student_marks = float(input(f"Enter {student_name}'s marks: "))
    names.append(student_name)
    marks.append(student_marks)

avg_marks = sum(marks) / len(marks)
print(f"\nAverage marks: {avg_marks:.2f}")

highest = marks[0]
for mark in marks:
    if mark > highest:
        highest = mark

topper_index = marks.index(highest)
print(f"Topper: {names[topper_index]} with marks: {highest:.2f}")

print("Students scoring above average:")
for i in range(len(marks)):
    if marks[i] > avg_marks:
        print(f"{names[i]}: {marks[i]:.2f}")
      
