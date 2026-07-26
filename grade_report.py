
Students=[
   {'name':'Shibe', 'Maths':50,'English':65,'Science':74},
   {'name':'Louis', 'Maths':45,'English':91,'Science':90},
   {'name':'Thapelo', 'Maths':81,'English':26,'Science':34},
   {'name':'Tlhompho', 'Maths':75,'English':56,'Science':61},
   {'name':'Hlogi', 'Maths':70,'English':89,'Science':45},
]

results=[]
all_averages=[]



for student in Students:
 
    Learner_name = student['name']
    marks1 = student['Maths']
    marks2 = student['English']
    marks3 = student['Science']

   
    total_marks = marks1 + marks2 + marks3
    Average = round(total_marks / 3,2)
    all_averages.append(Average)


if Average >=80:
   grade="A"

elif Average >=70:
   grade="B"

elif Average >=60:
   grade= "C"

elif Average >=50:
   grade="D"

else:
   grade="F"


if Average >=50:
   Status="PASS" 
else:
  Status= "FAIL"

  results.append({
     'name':student['name'],
     'Maths':marks1,
     'English':marks2,
     'sScience':marks3,
     'average': Average,
     'grade': grade,
     'status': Status
  
  })

  flag1 = ""
if marks1 < 40:
    flag1 = " -> Needs Intervention"

flag2 = ""
if marks2 < 40:
    flag2 = " -> Needs Intervention"

flag3 = ""
if marks3 < 40:
    flag3 = " -> Needs Intervention"

class_Average=round(sum(all_averages/len(all_averages,2)))
highest_mark=max(all_averages)
lowest_mark=min(all_averages)



print("\n================ CLASS REPORT ================")
print("Name     | Average | Grade | Status")
print("----------------------------------------------")

for student in results:
    print(student['name'], "  |", student['average'], "  |", student['grade'], "    |", student['status'])

print("----------------------------------------------")
print("Class Average :", class_Average)
print("Highest Avg   :", highest_mark)
print("Lowest Avg    :", lowest_mark)
print("==============================================\n")


while True:
    search_name = input("Enter student name to search (or 'exit' to quit): ").strip()

    if search_name.lower() == 'exit':
        print("\nThank you for using the Class Management System. Goodbye!")
        break
    found = False
    for student in results:
        if student['name'].lower() == search_name.lower():
            print("\n--- STUDENT REPORT CARD ---")
            print(f"Name    : {student['name']}")
            print(f"Maths   : {student['Maths']}")
            print(f"English : {student['English']}")
            print(f"Science : {student['Science']}")
            print(f"Average : {student['average']}")
            print(f"Grade   : {student['grade']}")
            print(f"Status  : {student['status']}")
            print("---------------------------\n")
            found = True
            break  

    if not found:
        print(f"\nStudent '{search_name}' was not found. Please try again.\n")






  




