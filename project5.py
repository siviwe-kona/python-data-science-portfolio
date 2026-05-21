students = [
        {"name": "Siviwe", "gpa": 3.887, "age": 20, "passed": True},
        {"name": "benny", "gpa": 3.567, "age": 21, "passed": True},
        {"name": "KAMO", "gpa": 2.880, "age": 19, "passed": True},
        {"name": "nande", "gpa": 1.889, "age": 22, "passed": False},
        {"name": "Thabo", "gpa": 1.500, "age": 23, "passed": False},
        {"name": "LENA", "gpa": 3.950, "age": 20, "passed": True},
    ]

def analyze_students(students):
    names_capitalized = [ s["name"].capitalize() for s in students ]
    gpas = [ s["gpa"] for s in students]
    rounded = list(map( lambda x : round(x,2) , gpas))
    failling = list(filter( lambda x : x <= 2.0 , gpas))
    passing = list(filter(lambda x : x >= 2.0 , gpas ))
    sorted_students = sorted(students, key=lambda s : s["gpa"] , reverse= True)
    for s in sorted_students :
        print(f"{s['name'].capitalize()} - {s['gpa']:.2f}")

    print("="*30)
    print("   FINAL SUMMARY")
    print("="*30)

    print(f"Total students   : {len(names_capitalized)}")
    print(f"Passing students : {len(passing)}")
    print(f"Highest GPA      : {max(gpas):.2f}")
    print(f"Lowest GPA       : {min(gpas):.2f}")
    print(f"Average GPA      : {sum(gpas)/len(gpas):.2f}")

    print("="*30)

analyze_students(students)


