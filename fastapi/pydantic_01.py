from pydantic import BaseModel, EmailStr,AnyUrl,Field
from typing import List,Dict,Optional,Annotated
class Patient(BaseModel):
#all fields are mandatory by default in a pydantic object
    name: Annotated[str,Field(max_length=50,title='Name of the patient',description='Give the name of the patient in less than 50 chars',examples=['Tanish'])]
    email: EmailStr 
    linkedin_url:Optional[AnyUrl]=None
    age: int
    weight: Annotated[float, Field(gt=0,strict=True)]#greater than zero constraint
    married: Annotated[bool,Field(default=None,description='Is the patient married or not')]
    allergies: Optional[List[str]] = Field(max_length=5)
    contact_details: Dict[str,str]

def insert_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print('inserted')

def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print('updated')

patient_info={'name':'nitish','age':30,'weight':75.2,'married':True,'allergies':['pollen','dust'],
              "contact_details":{'email':'abc@gmail.com','phone':'23456762'}}
#pydantic can internally convert string format into integer for example if i send '30' instead of 30
patient1 = Patient(**patient_info)
#** is used to unpack the dictionary
insert_patient_data(patient1) 