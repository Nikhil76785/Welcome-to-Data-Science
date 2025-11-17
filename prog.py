import numpy as np

data_type = [('name', 'S15'), ('class', int), ('height', float)]
students_details = [('Nikhil', 8, 164.5), ('Jathin', 8, 159.2), ('Ashrith', 7, 147.3), ('Ayansh', 8, 160.9), ('Sharan', 8, 167.9)]

students = np.array(students_details, dtype=data_type)
print("Original Array: ")
print(students)

print("Sort by Height:")
print(np.sort(students, order='height'))