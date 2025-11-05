# Integer and Float Variables
age = 20
average_score = 85.5

# Variable assignment
name = "Amina"
age = 20
average_score = 85.5

#string variable
greeting = "Hello " + name
print(greeting)

# Print Formatted String
print(f"{name} is {age} years old and has an average score of {average_score}.")

#lists
scores = [88, 92, 79, 95]
print(scores[0])  # First score

#Dictionaries
student = {
  "name": "Amina",
  "age": 20,
  "scores": [88, 92, 79, 95]
}
print(student["name"])

#Tuples
seat_position = (4, 7)   # Row 4, Column 7

#Sets
courses = {"Python101", "DataSci", "Python101"}
print(courses)  # {'Python101', 'DataSci'}

#Boolean
graduated = False
print(graduated)  # False

# Bring it all together
student = {
  "name": "Amina",
  "age": 20,
  "scores": [88, 92, 79, 95],
  "seat": (4, 7),
  "courses": {"Python101", "DataSci"},
  "graduated": False
}

print(f"Student {student['name']} scored {student['scores'][0]} in her first test.")
