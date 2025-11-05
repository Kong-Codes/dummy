#integers
a = 10
b = -5
c = 0

# print(type(a))
# variable assignment
name = 'Kingsley'
age = 25.233
graduated = True

# print(type(name))
# print(type(age))
# print(type(graduated))

# lists
scores = [50, 45, 44, 60]
# print(scores)
scores[2] = 55
scores.remove(45)
scores.append(70)

# print(scores)

#Tuples
justina_seat = (4, 7)
# print(justina_seat)

# Sets
courses = {'Maths', 'Biology', 'Chemistry', 'Chemistry', 'Chemistry'}
courses.add('Physics')
# list_courses = list(courses)
# print(courses)
# print(list_courses[0])

# Dictionaries
student = {
    'name': 'Justina',
    'scores': [50, 45.5, 44, 60],
    'age': 22,
    'courses': ('Maths', 'Biology', 'Chemistry', 'Physics'),
    'graduated': False
    }
    
"""i want 4 print statements that consist 
of the following:
(name) scored (score) in (course)
Hello Justina you scored 50 in Maths
Justina scored 45.5 in Biology
Justina scored 44 in Chemistry
Justina scored 60 in Physics
"""
# print(student)
# print(student['name'])
# print(student['scores'])
student['graduated'] = True
# print(student)

#print formatting
greeting = 'Hello ' + name
# print(greeting)
greeting = f'Hello {student["name"]}'
# print(greeting)

g = f"Hello {student['name']}. You are {student['age']} years old. You have scored {student['scores'][1]} in {student['courses'][0]}."
# print(g)
print(f"Hello {student['name']}, you scored {student['scores'][0]} in {student['courses'][0]}.")
print(f"Hello {student['name']}, you scored {student['scores'][1]} in {student['courses'][1]}.")
print(f"Hello {student['name']}, you scored {student['scores'][2]} in {student['courses'][2]}.")
print(f"Hello {student['name']}, you scored {student['scores'][3]} in {student['courses'][3]}.")