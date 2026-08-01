import copy
class Employee:
    def __init__(self, name, skills):
        self.name = name
        self.skills = skills

# list (mutable)
e1 = Employee("Alice", ["Python", "Django"])

# Shallow copy: nested objects still share references
e2 = copy.copy(e1)

# Deep copy: completely independent copy (even nested objects)
e3 = copy.deepcopy(e1)

e1.skills.append("React")
print(e1.skills)  # ["Python", "Django", "React"]
print(e2.skills)  # ["Python", "Django", "React"] (shallow: shares list!)
print(e3.skills)  # ["Python", "Django"]