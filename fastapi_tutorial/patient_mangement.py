from fastapi import FastAPI

app = FastAPI()
import json 


def load_data(file_path):
    with open(file_path,'r') as f:
        data = json.load(f)
    return data 

@app.get("/")
def read_root():
    return {"Hello": "Welcome to patient record management"}

@app.get('/about')
def about_info():
    return {'aobut':"This is a patient management Api."}

@app.get('/view')
def view():
    data = load_data('patient.json')

    return data 