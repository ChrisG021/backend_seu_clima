from .service.userService import UserService
from .db.prisma_client import prisma

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # Faltou isso!
    allow_credentials=True,
    allow_headers=["*"],
    allow_methods=["*"]
)
async def connectDb():
    await prisma.connect()
    print("conectou esta bosta")

@app.get("/")
async def root():
    await connectDb()
    return {"message": "Servidor Online"}

#check
@app.get("/users")
async def get_users(): 
    print("LOG : Pego os users")
    return await UserService.getUsers()

#check
@app.post("/users")
async def create_user(data:dict):
    print("LOG : Criando user => "+ str(data))
    
    return await UserService.createUser(data.get("username"),data.get("email"),data.get("password"))

#check
@app.get("/users/{email}")
async def get_user_by_email(email):
    print("LOG : Tentando achar o user pelo email => "+ str(email))
    
    return await UserService.getUserByEmail(email)

#check
@app.put("/users/{email}")
async def update_user_by_email(email, data:dict):
    print("LOG : Tentando atualizar o user pelo email => "+ str(email))
    
    return await UserService.updateUserByEmail(email,data.get("username"),data.get("password"))

@app.delete("/users/delete/{email}")
async def delete_user_by_email(email):
    print("LOG : Tentando deletar o user pelo email => "+ str(email))

    return await UserService.deleteUser(email)



