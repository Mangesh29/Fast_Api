from fastapi import FastAPI
from pydantic import BaseModel
from typing import List



app = FastAPI()


class Tea(BaseModel):  #   base model in pydantic

    id:int
    name :str
    origin :str


teas: List[Tea] = [] 

#decorates is super power


@app.get("/")
def read_root():
    return {"message": "Welcome to chai code"}

@app.get("/teas")
def get_teas():
    return teas



@app.post("/teas")
def add_tea(tea :Tea):
    teas.append(tea)
    return tea

@app.put("/teas/{tea_id}")
def update_tea(tea_id: int, updated_tea: Tea):
    for indax, tea in enumerate(teas):
        if tea.id ==  tea_id:
            teas[indax]= update_tea
            return update_tea
    return("Error :" "Tea not found")    

app.delete("/teas{tea_id}")
def delete_tea(tea_id :int):
    for indax, tea in enumerate(teas):
        if tea.id == tea_id:
            deleted = teas.pop(indax)
            return deleted
    return {"error :" "tea not found"}    
