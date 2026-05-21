import numpy as np

exam_results = np.array([
    [72, 85, 90],
    [88, 92, 78],
    [55, 60, 70],
    [95, 98, 100],
    [40, 55, 60]
])

print(exam_results.shape) # 5 students wrote 3 exams each
print(np.mean(exam_results , axis=1)) # average for the students
print(np.mean(exam_results , axis = 0)) # average score in exams
print(np.max(exam_results))
print(np.min(exam_results))
print(np.std(exam_results))

mask = exam_results >= 80
print(exam_results[mask])
print(np.mean(exam_results[: , 2]))

def grade(average) :
    if average >= 60 :
        return "Pass"
    else :
        return "Fail"
    
student_average = np.mean(exam_results , axis=1)
for avg in student_average :
    print(f"Average: {avg:.2f} - {grade(avg)}")