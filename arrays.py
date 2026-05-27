#Arrays

#main
classroom = ["Maximilian Rubenstein", "Ashley Garcia", "Skyler Pang", "Mia Pacheco", "Vitesh Potuhera", "Robert Perrucci", "Boris Adokou", "Ashley Garcia", "Alicia Perez", "Andrew Rizk"]

print(classroom[4])
print(classroom[4:7])

print(classroom)
classroom.append("Omar Abughazaleh")
del classroom[4]
print(classroom)

classroom.sort(key=len)
print(classroom)

import random

rand_student=random.choice(classroom)
print(rand_student)
