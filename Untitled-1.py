class Student:
    school_name = "COMSATS University"
    def __init__(self, name: str, roll_no: int):
        self.__name = name
        self.__roll_no = roll_no
    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str):
        if not value.strip():
            raise ValueError("Name cannot be empty.")
        self.__name = value

    @property
    def roll_no(self) -> int:
        return self.__roll_no

    @roll_no.setter
    def roll_no(self, value: int):
        if value <= 0:
            raise ValueError("Roll number must be a positive integer.")
        self.__roll_no = value
student1 = Student("awais", 102)
print(f"School Name: {Student.school_name}")
print(f"Student Name: {student1.name}")
print(f"Roll No: {student1.roll_no}")
student1.name = "babar"
student1.roll_no = 33
print(f"Updated Name: {student1.name}")
print(f"Updated Roll No: {student1.roll_no}")