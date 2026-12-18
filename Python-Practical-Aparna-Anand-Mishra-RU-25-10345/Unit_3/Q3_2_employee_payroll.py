# Name: Aparna Anand Mishra
# Roll No: RU-25-10345 

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id, self.name = emp_id, name
        self.department, self.base_salary = department, base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id} | {self.name} | {self.department} | Rs.{self.calculate_salary():.2f}"

class FullTimeEmployee(Employee):
    def __init__(self, *args, hra, da, bonus):
        super().__init__(*args)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, *args, hourly_rate, hours_worked):
        super().__init__(*args)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, *args, stipend, attendance_factor):
        super().__init__(*args)
        self.stipend, self.attendance_factor = stipend, attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

employees = [
    FullTimeEmployee("E01", "Asha", "IT", 30000, hra=6000, da=3000, bonus=2000),
    PartTimeEmployee("E02", "Ravi", "Support", 0, hourly_rate=250, hours_worked=60),
    Intern("E03", "Neha", "AI", 0, stipend=12000, attendance_factor=0.9)
]
print("MONTHLY PAYROLL REPORT")
total = 0
for employee in employees:
    salary = employee.calculate_salary()
    total += salary
    print(employee.display_info())
print("Total monthly expenditure: Rs.", round(total, 2))
