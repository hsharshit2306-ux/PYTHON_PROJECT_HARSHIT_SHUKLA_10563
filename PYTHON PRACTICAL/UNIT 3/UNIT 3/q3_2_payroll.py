# Name: HARSHIT SHUKLA
# Roll No: RU-25-10563
# Unit: 3
# Question: 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def role(self):
        return "Employee"

    def display_info(self):
        return (f"{self.emp_id:<6}{self.name:<14}{self.department:<12}"
                f"{self.role():<10}{self.calculate_salary():>12,.2f}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=20, da_pct=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus

    def calculate_salary(self):
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus

    def role(self):
        return "Full-Time"


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def role(self):
        return "Part-Time"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        factor = self.attendance_pct / 100
        return self.base_salary * factor

    def role(self):
        return "Intern"


def main():
    staff = [
        FullTimeEmployee("E101", "Dr. Sharma", "CSE", 80000, 20, 10, 15000),
        FullTimeEmployee("E102", "Prof. Mehta", "Maths", 70000, 20, 10, 10000),
        PartTimeEmployee("E201", "Anita Rao", "Physics", 800, 60),
        PartTimeEmployee("E202", "Rohit Jain", "CSE", 900, 45),
        Intern("E301", "Kunal", "CSE", 12000, 92),
        Intern("E302", "Neha", "Library", 10000, 80),
    ]

    print("=" * 62)
    print(f"{'MONTHLY PAYROLL REPORT':^62}")
    print("=" * 62)
    print(f"{'ID':<6}{'Name':<14}{'Dept':<12}{'Type':<10}{'Salary':>12}")
    print("-" * 62)
    total = 0
    for emp in staff:                      # polymorphism: same call, different behaviour
        print(emp.display_info())
        total += emp.calculate_salary()
    print("-" * 62)
    print(f"{'TOTAL EXPENDITURE':<42}{total:>20,.2f}")


if __name__ == "__main__":
    main()