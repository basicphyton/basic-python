class Patient:
    hospital_name = "City General Hospital"
    def __init__(self, patient_id: int, name: str, age: int, disease: str):
        self.__patient_id = patient_id
        self.__name = name
        self.__age = age
        self.__disease = disease
    @property
    def patient_id(self) -> int:
        return self.__patient_id
    @patient_id.setter
    def patient_id(self, value: int):
        if value > 0:
            self.__patient_id = value
        else:
            raise ValueError("Patient ID must be a positive integer.")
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
    def age(self) -> int:
        return self.__age
    @age.setter
    def age(self, value: int):
        if value >= 0:
            self.__age = value
        else:
            raise ValueError("Age cannot be negative.")
    @property
    def disease(self) -> str:
        return self.__disease
    @disease.setter
    def disease(self, value: str):
        if value.strip():
            self.__disease = value
        else:
            raise ValueError("Disease description cannot be empty.")
    def display_patient_details(self):
        print(f"--- {Patient.hospital_name} Record ")
        print(f"ID: {self.patient_id}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Diagnosed Condition: {self.disease}")
patient1 = Patient(patient_id=501, name="eman", age=20, disease="feaver ill")
print(patient1.name)     
print(patient1.disease) 
print(Patient.hospital_name) 
patient1.age = 36
patient1.disease = "feaver"
patient1.display_patient_details()