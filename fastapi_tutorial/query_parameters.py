from fastapi import FastAPI,Query ,HTTPException
from patient_mangement import load_data 

app = FastAPI()

@app.get("/")
def home_view():

    return {'Hello':"welcome to patient management API."}

@app.get('/sort')
def sort_patients(sort_by: str = Query(...,description="sort by on the basis of height weight or bmi"),
                  order: str = Query('asc',description='order by asc or desc')):
    valid_fields = ['height','weight','bmi']
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400,detail=f'invalid fields select from {valid_fields}')
    if order not in ['asc','desc']:
        raise HTTPException(status_code=400,detail=f'Invalid order select between asc and desc')
    data = load_data('patient.json')
    sort_order = True if order =='desc' else False 
    sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by, 0), reverse=sort_order)
    

    return sorted_data