
# STEP 1: Import ABC and abstractmethod for ABSTRACTION

from abc import ABC, abstractmethod

-
# STEP 2: Create an ABSTRACT CLASS named Employee
# Demonstrates ENCAPSULATION and ABSTRACTION

class Employee(ABC):
    def __init__(self, emp_id, name, basic_salary):
        # Private variables (Data Hiding using __)
        self.__emp_id = emp_id          
        self.__name = name              
        self.__basic_salary = basic_salary 

    # --- Getter and Setter Methods (Encapsulation) ---
    @property
    def name(self):
        return self.__name

    @property
    def emp_id(self):
        return self.__emp_id

    @property
    def basic_salary(self):
        return self.__basic_salary

    @basic_salary.setter
    def basic_salary(self, value):
        if value > 0:
            self.__basic_salary = value
        else:
            print("Salary must be positive!")

    # --- Abstract Method ---
    @abstractmethod
    def calculate_salary(self):
        """Must be implemented by child classes"""
        pass



# STEP 3: Create PermanentEmployee class
# Demonstrates INHERITANCE and POLYMORPHISM

class PermanentEmployee(Employee):
    def __init__(self, emp_id, name, basic_salary, allowance):
        super().__init__(emp_id, name, basic_salary)
        self.__allowance = allowance  # Private specific attribute

    # Overriding abstract method
    def calculate_salary(self):
        # Accessing basic_salary via the property/getter
        return self.basic_salary + self.__allowance



# STEP 4: Create ContractEmployee class
# Demonstrates POLYMORPHISM

class ContractEmployee(Employee):
    def __init__(self, emp_id, name, hourly_rate, hours_worked):
        # We treat basic_salary as the hourly_rate here
        super().__init__(emp_id, name, hourly_rate)
        self.__hours_worked = hours_worked

    # Overriding abstract method
    def calculate_salary(self):
        return self.basic_salary * self.__hours_worked



# STEP 5: Create PayrollSystem class
# Demonstrates RUNTIME POLYMORPHISM

class PayrollSystem:
    def __init__(self):
        self.__employee_list = []  # Private list of employees

    def add_employee(self, employee):
        # Accepts any object derived from Employee
        self.__employee_list.append(employee)

    def show_payroll(self):
        print(f"{'ID':<5} | {'Name':<15} | {'Monthly Salary':<10}")
        print("-" * 40)
        for emp in self.__employee_list:
            # Polymorphism: calculate_salary() behaves differently 
            # based on the actual object type (Permanent vs Contract)
            print(f"{emp.emp_id:<5} | {emp.name:<15} | ${emp.calculate_salary():,.2f}")



# STEP 6: MAIN PROGRAM
# Object creation and method calling

if __name__ == "__main__":
    # Initialize system
    payroll = PayrollSystem()

    # Create objects (Permanent: ID, Name, Basic, Allowance)
    p_emp = PermanentEmployee(101, "Sarah Connor", 5000, 1200)
    
    # Create objects (Contract: ID, Name, Hourly Rate, Hours)
    c_emp = ContractEmployee(102, "John Doe", 45, 160)

    # Add to system
    payroll.add_employee(p_emp)
    payroll.add_employee(c_emp)

    # Display results
    print("--- EMPLOYEE PAYROLL REPORT ---")
    payroll.show_payroll()