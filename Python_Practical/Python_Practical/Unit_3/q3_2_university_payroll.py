"""
Name: Suraj kumar
Roll Number: RU-25-11497
Unit: Unit 3 - Object-Oriented Programming in Python
Question Number: 3.2 - University Employee & Payroll System
"""


class Employee:
    def __init__(self, emp_id: str, name: str, department: str, base_salary: float):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self) -> float:
        return self.base_salary

    def display_info(self) -> None:
        print(f"[{self.emp_id}] {self.name} ({self.department}) | Monthly Pay: Rs. {self.calculate_salary():,.2f}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self) -> float:
        return self.base_salary + self.hra + self.da + self.bonus

    def display_info(self) -> None:
        print(f"[Full-Time] {self.emp_id} - {self.name} ({self.department}) | Salary: Rs. {self.calculate_salary():,.2f}")


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0.0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self) -> float:
        return self.hourly_rate * self.hours_worked

    def display_info(self) -> None:
        print(f"[Part-Time] {self.emp_id} - {self.name} ({self.department}) | Salary: Rs. {self.calculate_salary():,.2f}")


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_factor = attendance_factor  # e.g., 0.90 for 90% attendance

    def calculate_salary(self) -> float:
        return self.base_salary * self.attendance_factor

    def display_info(self) -> None:
        print(f"[Intern]    {self.emp_id} - {self.name} ({self.department}) | Stipend: Rs. {self.calculate_salary():,.2f}")


def main():
    employees = [
        FullTimeEmployee("E101", "Dr. Meera Sharma", "Computer Science", 65000, 13000, 6500, 8000),
        FullTimeEmployee("E102", "Prof. Rajesh Verma", "Mathematics", 58000, 11600, 5800, 5000),
        PartTimeEmployee("E201", "Anita Patel", "Physics Lab", 500, 48),
        Intern("E301", "Rohan Das", "AI Research", 15000, 0.92),
    ]

    print("=== University Monthly Payroll Report ===")
    total_expenditure = 0.0
    for emp in employees:
        emp.display_info()
        total_expenditure += emp.calculate_salary()

    print("-" * 60)
    print(f"Total Monthly Payroll Expenditure: Rs. {total_expenditure:,.2f}")


if __name__ == "__main__":
    main()
