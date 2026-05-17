from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pymongo import MongoClient
from datetime import datetime
import os
app = FastAPI()

app.add_middleware(
    CORSMiddleware, 
    allow_origins= ["*"],
    allow_methods= ["*"],
    allow_headers=["*"]
)

client = MongoClient(os.environ["mongodb://ISIS2304D03202610:u6sdHdvHw6ug@157.253.236.88:8087"])
db = client["ISIS2304D03202610"]

@app.get("/")
def inicio():
    return {"Estado": "API Funcionando correctamente"}

@app.get("/proveedores")
def get_proveedores():
    return list(db["proveedores"].find({},{"_id":0}))

@app.get("/proveedores/{bebida_id}")
def get_proveedor_bebida(bebida_id:int):
    proveedor = db["proveedores"].find_one({"bebidas_suministradas":bebida_id},{"_id":0})
    return proveedor or {}

@app.post("/proveedores")
def post_proveedor(datos:dict):
    datos["fecha_registro"] = datetime.now().isoformat()
    db["proveedores"].insert_one(datos)
    return {"mensaje": "proveedor registrado"}

@app.put("/proveedores/{nombre}")
def update_proveedor(nombre:str, datos:dict):
    resultado = db["proveedores"].replace_one({"nombre": nombre} , datos)
    return {"mensaje": "proveedor actualizado correctamente"}

@app.patch("/proveedores/{nombre}")
def patch_proveedor(nombre:str, datos:dict):
    resultado = db["proveedores"].update_one({"nombre":nombre}, {"$set":datos})
    return {"mensaje": "campos actualizado correctamente"}

@app.delete("/proveedores/{nombre}")
def delete_proveedor(nombre:str):
    resultado = db["proveedores"].delete_one({"nombre":nombre})
    return {"mensaje": f"proveedor {nombre} eliminado"}

