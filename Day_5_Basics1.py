#Dictionary

student={"name":"Anil", "age":56, "name":"Habib", "age": 20}
print(student)
print(student["age"])
print(student["name"]) # Here we will only get age and name of Habib as output as in dictionary only latest key value pairs are considered if they have the same names of keys


student_2={"name":"Jack", "age": 23}

print(student_2)
student_2["age"]=50 # Updated the age of student
student_2["city"]="Bambarbolistan" # Updated the city
print(student_2)
print(student_2["age"])
print(student_2["city"])

for dict_2 in student_2: #Running a for loop over dictionary and printing result
    print(student_2[dict_2])

#Trying to update the values in the dictionary using if condition
for dict in list(student_2):
    if student_2["age"]>=50:
        student_2["Citizen Type"]="Senior Citizen"
print(student_2)   #Mistake- Here loop was not needed, its checking the same thing again and again, tried to fix it below

if student_2["age"] >= 50:
    student_2["Citizen Type"] = "Senior Citizen"
print(student_2)

