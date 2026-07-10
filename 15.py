def result(m1, m2, m3, m4, m5):
    total = m1 + m2 + m3 + m4 + m5
    percentage = total / 5

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "Fail"

    return total, percentage, grade

marks = []

for i in range(5):
    marks.append(float(input(f"Enter marks of Subject {i+1}: ")))

total, percentage, grade = result(*marks)

print("Total =", total)
print("Percentage =", percentage)
print("Grade =", grade)