# Aula09 - Utilização do FastAPI
from fastapi import FastAPI

app = FastAPI()
# print(app)

# para rodar => uvicorn nomeArquivo:app --reload
# localhost:8000

# /redocs => documentação automática
# /docs => documentação automática

@app.get('/')
def inicio():
   return {'Mensagem': 'Hello World'}