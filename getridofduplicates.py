#Dictionary of students(id)
student_data = {
"Id1": {"name":"Sara", "class":"v", "subject integration":"English, Maths, Science"},
"Id2": {"name":"David", "class":"v", "subject integration":"English, Maths, Science"},
"Id3": {"name":"Sara", "class":"v", "subject integration":"English, Maths, Science"},
"Id4": {"name":"Surya", "class":"v", "subject integration":"English, Maths, Science"},
"Id5": {"name":"Ferin", "class":"v", "subject integration":"English, Maths, Science"}
}
result={}
seen_keys=[]#Using a list instead of a set

for student_id, details in student_data.items():
    unique_key=(details["name"], details["class"]),details["subject integration"]

    if unique_key not in seen_keys:
        seen_keys.append(unique_key)
        result[student_id] = details

#Print output line to line
for k, v in result.items():
        print(k, ":", v)