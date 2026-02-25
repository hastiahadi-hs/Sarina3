students = (
    {"name":"Sarina","Score":18},
    {"name":"Saina","Score":20},
    {"name":"Helena","Score":19}
           )
sum=0
maxS=0
bestS=0
for student in students:
    score = student["Score"]
    sum+=score
    if score>maxS:
        maxS=score
        bestS=student["name"]
        avgScore=sum/len(students)
print("Top score: ",maxS)
print("Best Student: ",bestS)
print("Average Score: ",avgScore)

