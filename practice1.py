def calculate_grade(marks_string):
    # Split the string and convert to float
    marks = list(map(float, marks_string.split()))
    
    if len(marks) != 5:
        print("Error: Please enter exactly 5 marks.")
        return

    # Calculate average
    average = sum(marks) / 5

    # Determine grade
    if average >= 90:
        grade = 'A'
    elif average >= 75:
        grade = 'B'
    elif average >= 60:
        grade = 'C'
    elif average >= 50:
        grade = 'D'
    else:
        grade = 'Fail'

    # Print results
    print(f"Average Marks: {average:.2f}")
    print(f"Grade: {grade}")

