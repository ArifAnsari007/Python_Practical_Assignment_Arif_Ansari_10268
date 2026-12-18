# Name: __________  Roll No: __________  Unit: 3  Question: 3.2
class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(self.emp_id, self.name, self.department,
              "Monthly salary:", round(self.calculate_salary(), 2))

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours = hourly_rate, hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend, self.attendance_factor = stipend, attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

employees = [
    FullTimeEmployee(101, "Aman", "IT", 30000, 6000, 3000, 2000),
    PartTimeEmployee(102, "Riya", "HR", 500, 40),
    Intern(103, "Karan", "IT", 10000, 0.90)
]

total = 0
print("--- MONTHLY PAYROLL ---")
for emp in employees:
    emp.display_info()
    total += emp.calculate_salary()
print("Total monthly expenditure:", round(total, 2))
