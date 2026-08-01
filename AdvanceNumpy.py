# import numpy as np

# # Data array
# data = np.array([85, 42, 91, 67, 55, 78, 95, 38])

# # Simple condition: Pass/Fail
# result = np.where(data > 70, "Pass", "Fail")
# print("Pass/Fail:", result)
# # Output: ['Pass' 'Fail' 'Pass' 'Fail' 'Fail' 'Pass' 'Pass' 'Fail']

# # Nested conditions: Grading system
# grades = np.where(data >= 90, "A",
#           np.where(data >= 80, "B",
#           np.where(data >= 70, "C",
#           np.where(data >= 60, "D", "F"))))

# print("Grades:", grades)
# # Output: ['B' 'F' 'A' 'D' 'F' 'C' 'A' 'F']


# # Replace values conditionally
# cleaned = np.where(data<50,np.nan,data)
# print(cleaned)



# #Find indices where condition is true
# indices = np.where(data>80)
# print(data[indices])





#                     STRUCTURED ARRAY
import numpy as np

# Define a structured dtype
dt = np.dtype([('name', 'U20'), ('age', 'i4'), ('salary', 'f8')])

# Create structured array
employees = np.array([
    ('Alice', 28, 75000.0),
    ('Bob', 35, 65000.0),
    ('Carol', 31, 72000.0)
], dtype=dt)

# Access by field name
print(employees['name'])    # ['Alice' 'Bob' 'Carol']
print(employees['salary'])  # [75000. 65000. 72000.]
print(employees[0])         # ('Alice', 28, 75000.)



#   Filter
high_salary = employees[employees['salary'] > 70000]
print(high_salary)



