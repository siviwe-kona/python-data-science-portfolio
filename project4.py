student = [ {"name" : "Siviwe" , "age" : 20 , "gpa" : 3.887 , "passed" : True} ,
           {"name" : "Benny" , "age" : 21 , "gpa" : 3.567 , "passed" : True} ,
           {"name" : "Kamo" , "age" : 19 ,"gpa" : 2.880 , "passed" : True} ,
           {"name" : "Nande" , "age" : 22 , "gpa" : 1.889 , "passed" : False}
        ]




def calculate_status(gpa) :
    if gpa >= 3.5 :
        return "Dean's list"
    elif gpa >= 2.0 :
        return "Passing"
    else :
        return "Academic Probation"
    
def get_average(gpa_list) :
    total = sum(gpa_list)
    result = total/len(gpa_list)
    return result

def count_passed(students) :
    passed_count = 0
    for s in students:
        if s["passed"] :
            passed_count += 1
    return passed_count

def final_summary(students):

    gpa_list = []
    for s in students:
            gpa_list.append(s["gpa"])

    for s in students:
        if s["gpa"] == max(gpa_list) :
            highest_student = s["name"]
        
    for s in students:
        if s["gpa"] == min(gpa_list) :
            lowest_student = s["name"]

        
    
    average = get_average(gpa_list)
    passed = count_passed(students)

    print("="*30)
    print("    FINAL SUMMARY")
    print("="*30)

    print(f"Highest GPA : {highest_student} - {max(gpa_list):.2f}")
    print(f"Lowest GPA  : {lowest_student} - {min(gpa_list):.2f}")
    print(f"Average GPA : {average:.2f}")
    print(f"People who passed: {passed}")

    print("="*30)
    

final_summary(student)