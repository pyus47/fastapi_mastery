from fastapi import FastAPI ,Path, HTTPException
import json 
from patient_mangement import load_data

app = FastAPI() 


@app.get("/")
def root_view():
    return {'Hello':{'Welcome to fastapi parameters page'}}
# changing to url to get specific data making dynamic url 
@app.get('/view/{patient_id}')
# path funtion can help us add description example and validation of data 
def get_patient(patient_id:str =Path(...,description="Id of patient",example='P001')):
    data = load_data('patient.json')
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code= 404,detail='Patient Not Found')