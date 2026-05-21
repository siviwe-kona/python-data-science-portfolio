
student = [ {"name" : "Siviwe" , "age" : 20 , "gpa" : 3.887 , "passed" : True} ,
           {"name" : "Benny" , "age" : 21 , "gpa" : 3.567 , "passed" : True} ,
           {"name" : "Kamo" , "age" : 19 ,"gpa" : 2.880 , "passed" : True} ,
           {"name" : "Nande" , "age" : 22 , "gpa" : 1.889 , "passed" : False}
        ]

gpa_list = []


for s in student :
     gpa_list.append(s['gpa'])
     if s["gpa"] >= 3.5 :
          status = "Dean's list"   
     elif s["gpa"] >= 2.0 :
          status = "Passing"    
     else :
          status = "Academic Probation"
          
     print(f"{s['name']} - GPA : {s['gpa']:.2f} - status : {status}")

print(max(gpa_list))
print(min(gpa_list))
print(sum(gpa_list)/len(student))

passed_count = 0
for s in student :
     if s["passed"] :
          passed_count += 1

print(passed_count)
     
print("="*30)

print("OVERALL SUMMARY OF STUDENT'S PERFOMANCE")
for s in student:
     if s['gpa'] == max(gpa_list) :
          print(f"Highest student : {s['name']} - GPA : {max(gpa_list)}")
for s in student:
     if s['gpa'] == min(gpa_list) :
          print(f"Lowest student : {s['name']} - GPA : {min(gpa_list)}")
print(f"Average of the class : {sum(gpa_list)/len(student):.2f}")
print(f"Students who passed : {passed_count}")

print("="*30)