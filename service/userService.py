from ..db.prisma_client import prisma
from prisma.errors import PrismaError
import asyncio



class UserService:
    
    @staticmethod
    async def getUsers():
        
        try:
            users= await prisma.user.find_many()
            return {
                "message" : "Requisição bem sucedida",
                "status": 200,
                "data" : users,
                "total": len(users)
            }
    
        except PrismaError as error:
            return{
                "message":"Erro na busca do usuário",
                "status": 404,
                "error": error
            }
            
    @staticmethod
    async def createUser(name,email,password):
        try:
            user = await prisma.user.create(data={
                "username":name,
                "email":email,
                "password":password
                })
            return {
                "message":"Usuário adicionado criado com sucesso",
                "status": 200,
                "data":user
            }
        except PrismaError as error:
            return {
                "message":"Erro ao adicionar o usuário",
                "status": 500,
                "erro":error
            }
    
    @staticmethod
    async def getUserByEmail(email):
        try:
            user = await prisma.user.find_unique(where={"email":email})
            if user == None:
                return {
                    "message":"Usuario nao encontrado",
                    "status" : 404
                }
            return {
                "message":"Usuario encontrado",
                "status": 200,
                "data":user
            }
            
    
        except PrismaError  as error :
            return{
                "message":"Error in find user",
                "status": 500,
                "erro":error
            }
    
    @staticmethod
    async def updateUserByEmail(email,name,password):
        try:
            if(name == ""):
                return{
                    "message":"Campo nome vazio"
                }
            elif(password == ""):
                return{
                    "message":"Campo senha vazio"
                }
                
            user = await prisma.user.update(where={"email":email},data={"username":name,"password":password})
            
            return {
                "message":"Usuario atualizado com sucesso",
                "status": 200,
                "data":user               
            }
    
        except PrismaError as error:
            return{
                "message":f"Erro ao atualizar (email: {email} )",
                "statusCode":500,
                "error":error
                }
    
    @staticmethod
    async def deleteUser(email):
        try:
            await prisma.user.delete(where={"email":email})
            return{
                "message":"Deu bom",
                "statusCode":201
            }
        except PrismaError as error:
            return{
                "message":f"Erro ao deletar (email: {email} )",
                "statusCode":500,
                "error":error
            }


   