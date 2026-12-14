# Aula10 - Utilizando Path Parameter
from fastapi import FastAPI

app = FastAPI()
# para rodar => uvicorn nomeArquivo:app --reload
# localhost:8000

# /redocs => documentação automática
# /docs => documentação automática

@app.get('/')
def inicio():
   return {'Mensagem': 'Hello World'}

jogadores = {
   1: {
      'nome': 'John Doe',
      'idade': 30,
      'time': 'Ibis'
   },

   2: {
      'nome': 'Mike Doe',
      'idade': 28,
      'time': 'Ibis-Sul'
   },
}

@app.get('/jogadores')
def listar_jogadores():
   return jogadores

# Path Parameter => localhost:8000/jogadores/1
@app.get('/busca-jogador/{jogador_id}')
def obter_jogador(jogador_id: int):
   return jogadores[jogador_id]

