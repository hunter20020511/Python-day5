people=[{"name":"John", "age":45, "City":"New York"},{"name":"Xi", "age":56, "City":"Shillong"},{"name":"Reek","age":12, "City":"Hyderabad"}]

for person in people:
    if person["age"]<18:
        person["Category"]="Minor"
    elif person["age"]>65:
        person["Category"]="Old/Senior"
    else:
        person["Category"]="Adult"
    
print(people)

people_2 = {"name": "John", "age": 66, "city": "New York"}

counts = {"Minor": 0,"Senior Citizen": 0, "Adult": 0}

if people_2["age"] < 18:
    counts["Minor"] += 1
elif people_2["age"] > 65:
    counts["Senior Citizen"] += 1
else:
    counts["Adult"] += 1

print(counts)

for person in people:
    if person["age"]<18:
        counts["Minor"]+=1
    elif person["age"]>65:
        counts["Senior Citizen"]+=1
    else:
        counts["Adult"]+=1
print(people)
print(counts)