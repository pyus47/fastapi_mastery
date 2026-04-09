from pydantic import BaseModel


class Patient(BaseModel):
    age: int 
    name: str 


def insert_data_into(patient:Patient):
    print(patient.name)
    print(patient.age)

    print('inserted')

def update_data(patient:Patient):
    print(patient.name)
    print(patient.age)

    print("updated the the data") 

patient_info = {'name':'usama','age':"30"}

patient = Patient(**patient_info)

insert_data_into(patient)
