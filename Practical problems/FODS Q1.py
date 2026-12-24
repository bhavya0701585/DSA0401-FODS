import numpy as np

n = 4

subjects = ["Math", "Science", "English", "History"]

student_scores = np.zeros((n, 4))

print("Enter marks of 4 students:")

for i in range(n):
    print("\nStudent", i + 1)
    for j in range(4):
        student_scores[i][j] = float(input("Enter " + subjects[j] + " marks: "))

avg_scores = np.mean(student_scores, axis=0)

print("\nAverage Marks:")

for i in range(4):
    print(subjects[i], ":", avg_scores[i])

highest = np.argmax(avg_scores)

print("\nSubject with highest average:", subjects[highest])
print("Highest average score:", avg_scores[highest])
