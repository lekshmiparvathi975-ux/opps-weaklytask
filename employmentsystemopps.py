class Employee:

    # Constructor to initialize employee details
    def __init__(self, name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary

    # Method to increase salary
    def increase_salary(self, amount):
        self.salary += amount
        print("Salary increased by:", amount)

    # Method to display employee details
    def display_details(self):
        print("\nEmployee Name:", self.name)
        print("Employee ID:", self.emp_id)
        print("Salary:", self.salary)


# Creating object
emp1 = Employee("Lekshmi", "EMP101", 30000)

# Calling methods
emp1.display_details()
emp1.increase_salary(5000)
emp1.display_details()
