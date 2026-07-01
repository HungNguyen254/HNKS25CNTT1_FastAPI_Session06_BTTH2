students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]
from fastapi import FastAPI,status,HTTPException
app = FastAPI()
@app.post('/students',status_code=status.HTTP_201_CREATED)
def add_student(new_code: str,new_name:str,new_email:str,new_age:int):
    for i in students:
        if i['code'] == new_code:
            raise HTTPException(status_code=404,detail='ERROR: THIS CODE HAS EXCISTED')
    if new_name == '':
        raise HTTPException(status_code= 400,detail='NAME CANT EMPTY')
    if new_email == '':
        raise HTTPException(status_code= 400,detail='EMail CANT EMPTY')
    if new_age < 0:
        raise HTTPException(status_code= 400,detail='AGE MUST HIGHER THAN 0')
    students.append({
        'id' : len(students) + 1,
        'code' : new_code,
        'name' : new_name,
        'email' : new_email,
        'age' : new_age
    })
    return {'message':'Added new student complete'}
@app.get('/students')
def View_student():
    return {'message':'List Student','data':students}
@app.get('/student/{student_id}')
def search_student(student_id:int):
    flag = False
    for i in students:
        if i['id'] == student_id:
            return {'message':'Student','data':i}
    if flag == False:
        return {'message':'Student not found'}
@app.put('/student/{student_id}')
def update_student(student_id:int,update_student_email : str,update_student_name :str,update_student_age:int):
    flag = False
    for i in students:
        if i['id'] == student_id:
            flag = True      
            if update_student_name == '':
                raise HTTPException(status_code= 400,detail='NAME CANT EMPTY')  
            if update_student_email == '':
                raise HTTPException(status_code= 400,detail='EMail CANT EMPTY')
            if update_student_age < 0:
                raise HTTPException(status_code= 400,detail='AGE MUST HIGHER THAN 0')
            i['name'] = update_student_name
            i['email'] = update_student_email
            i['age'] = update_student_age
            return {'message':'Update Has Done'}
    if flag == False:
        return {'message':'Student id not found'}
@app.delete('/student/{student_id}')
def delete_student(student_id:int):
    flag = False
    for i in students:
        if i['id'] == student_id:
            flag = True
            students.remove(i)
            return {'message':'Delete completed'}
    if flag == False:
        return {'message':'Student not found'}
@app.get('/student')
def filter_student(Name_filter: str,max_age : int,min_age:int):
    result = []
    for i in students:
        if min_age <= i['age'] <= max_age and (Name_filter in i['name'] or Name_filter in i['email'] or Name_filter in i['code']):
            result.append(i)
            return {'message':'filter Result','data':result}
            
        