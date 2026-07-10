dictionary = {"Alice": 85, "Bob": 72, "Charlie": 78, "Diana": 23, "Ethan": 95}

total = 0
for mark in dictionary.values():
    total += mark
avg = total / len(dictionary)

top = max(dictionary, key=dictionary.get)
bottom = min(dictionary, key=dictionary.get)

print("The average is", avg)
print("The top student is", top, dictionary[top])
print("The worst student is", bottom, dictionary[bottom])

name = input()
print(dictionary.get(name, "Student not found"))