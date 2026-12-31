from pydantic import BaseModel

class Address(BaseModel):

    city: str
    state: str
    pin: str
class Patient(BaseModel):

    name: str
    gender: str
    age:int
    address: Address

def update_patient_data(patient:Patient):  

    print(patient.name)
    print(patient.age)
    print(patient.address.city)
    print(patient.address.pincode)
    print('updated')

address_dict= {'city':'gurgaon','state':'haryana','pin':'122001'}

address_1=Address(**address_dict)
patient_dict={'name':'nitish','gender':'male','age':35,'address':address_1}
patient_1=Patient(**patient_dict)
update_patient_data(patient_1)
#better organisation of data
#code reusability
#readability
#validation