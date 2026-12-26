from fastapi import FastAPI, Path, HTTPException, Query
app = FastAPI()
def load_data():
    with open('patient.json','r') as f:
        data = json.load(f)
    return data
@app.get("/") #api se data laa kr dekhna chahate hai 
def hello():
    return {'message':'Pateint Management API system'}
@app.get('/about')
def about():
    return {'message':'A fully functional API to  your pateint records'}
@app.get('/view')
def view():
    data = load_data()

    return data
@app.get('/patient/{patient_id}')
def view_patient(patient_id: str = Path(...,description= 'Id of the pateint in Db', example = 'P001') ):#in docs it will bw written path paramater is required 
    # load all the patients
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code = 404, detail = 'Pateint not Found')
    # return {'error':'pateint not found'}
@app.get("/sort")
def sort_patients(sort_by: str = Query(...,description = "Sort in the basis of height,weight or bmi"), order:str= Query('asc', description= 'Sort in asc or desc order')):
    if sort_by not in valid_fields:
        raise HTTPException(status_code = 400,detail = 'Invalid field select from {valid_fields')
    if order not in ['asc','desc']:
        raise HTTPException(status_code = 400,detail = 'Invalid order select between asc and desc')
    data = load_data()
    sort_order = True if order == 'desc' else False
    sorted_data =  sorted(my_dict.values(), key = lambda x:x.get("sort_by",0),reverse = sort_order)