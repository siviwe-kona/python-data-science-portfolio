student = [ {"name" : "Siviwe" , "age" : 20 , "gpa" : 3.887 , "passed" : True} ,
           {"name" : "Benny" , "age" : 21 , "gpa" : 3.567 , "passed" : True} ,
           {"name" : "Kamo" , "age" : 19 ,"gpa" : 2.880 , "passed" : False} ,
           {"name" : "Nande" , "age" : 22 , "gpa" : 1.889 , "passed" : False}
        ]

print(student)


print(f"Student 3 - Name : {student[2]['name']} , GPA : {student[2]['gpa']:.2f}")

student[0]["scholarship"] = True
print(student)

gpa_list = []

for s in student :
    gpa_list.append(s['gpa'])
print(gpa_list)
print(max(gpa_list))


print("="*30)
print("    STUDENT SUMMARY   ")
print("="*30)

print(f"Total students : {len(student)}")
print(f"Scholarship : {student[0]['name']}")
print(f"Highest GPA : {max(gpa_list):.2f}")

print("="*30)
