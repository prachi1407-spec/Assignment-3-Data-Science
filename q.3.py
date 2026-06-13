class Employee:
    def __init__(self, employee_id, name, salary):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary             # A constructor is used to initialize object attributes
                                         
emp1 = Employee(101, "Prachi", 50000)

print("Employee ID:", emp1.employee_id)     # when an object is created.
print("Name:", emp1.name)
print("Salary:", emp1.salary)