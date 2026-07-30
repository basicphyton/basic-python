class Employee:
    company_name = "comapny name"
    def __init__(self, emp_id: int, name: str, salary: float):
        self.__emp_id = emp_id
        self.__name = name
        self.__salary = salary
    @property
    def emp_id(self) -> int:
        return self.__emp_id
    @emp_id.setter
    def emp_id(self, value: int):
        if value > 0:
            self.__emp_id = value
        else:
            raise ValueError("Employee ID must be a positive integer.")
    @property
    def name(self) -> str:
        return self.__name
    @name.setter
    def name(self, value: str):
        if value.strip():
            self.__name = value
        else:
            raise ValueError("Name cannot be empty.")
    @property
    def salary(self) -> float:
        return self.__salary
    @salary.setter
    def salary(self, value: float):
        if value >= 0:
            self.__salary = value
        else:
            raise ValueError("Salary cannot be negative.")
    def display_info(self):
        print(f"Company: {Employee.company_name}")
        print(f"ID: {self.emp_id} | Name: {self.name} | Salary:Rs{self.salary:,.2f}")
emp = Employee(103, "khalid", 75000.00)
print(emp.name)      
print(emp.salary)    
print(Employee.company_name) 
emp.salary = 82000.00
emp.name = "sana"
emp.display_info()