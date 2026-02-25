students = (
    {"name":"Sarina","Score":18},
    {"name":"Saina","Score":20},
    {"name":"Helena","Score":19}
           )
newStudents = []
for student in students:
    if student["Score"] > 12:
        newStudents.append(student)
        match student["Score"]:
            case Score if Score > 12:
                print(student["name"],"Passed:")
            case 12:
                print(student["name"],"Acceptable:")
            case _:
                print(student["name"],"Failed:")
print(newStudents)


