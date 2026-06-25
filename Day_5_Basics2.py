people=[{"name":"John", "age":45, "City":"New York"},{"name":"Xi", "age":56, "City":"Shillong"},{"name":"Reek","age":12, "City":"Hyderabad"}]

for person in people:
    if person["age"]<18:
        person["Category"]="Minor"
    elif person["age"]>65:
        person["Category"]="Senior"
    else:
        person["Category"]="Adult"
    
print(people)
#Looping through single dictionary
people_2 = {"name": "John", "age": 66, "city": "New York"}

counts = {"Minor": 0,"Senior": 0, "Adult": 0}

if people_2["age"] < 18:
    counts["Minor"] += 1
elif people_2["age"] > 65:
    counts["Senior"] += 1
else:
    counts["Adult"] += 1

print(counts)

#looping through list of dicionary
for person in people:
    if person["age"]<18:
        counts["Minor"]+=1
    elif person["age"]>65:
        counts["Senior"]+=1
    else:
        counts["Adult"]+=1
print(people)
print(counts)