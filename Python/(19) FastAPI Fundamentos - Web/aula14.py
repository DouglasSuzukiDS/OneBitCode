# Aula14 - Resolução 1 - Consulta cursos por formação
from fastapi import FastAPI, HTTPException

# ​Nesse exercício, você deve considerar o seguinte dicionário de exemplo:

cursos = {	 
   1: {
        "nome": "Dominando o Python",
        "nivel": "básico",
        "formacao": "Python Fundamentos"
    },
    2: {
        "nome": "Automação de Tarefas",
        "nivel": "intermediário",
        "formacao": "Automação"
    },
    3: {
        "nome": "Automação com Selenium",
        "nível": "intermediário",
        "formacao": "Automação"
    }
}

# Dado o dicionário acima, você deve criar um endpoint utilizando path parameter e query parameter para conseguir listar todos os cursos de uma determinada formação.

app = FastAPI()

# => /cursos/PythonFundamentos
@app.get('/cursos/{formacao}')
def listar_curso_path_params(formacao: str):
   resultado = []

   for curso_id in cursos:
      if cursos[curso_id]['formacao'] == formacao:
         resultado.append(cursos[curso_id])

   if not resultado:
      return { 'Erro': 'Curso nao localizado.' }

   return resultado

# => /cursos/?formacao=PythonFundamentos
@app.get('/cursos')
def listar_curso_query_params(formacao: str):
   resultado = []

   for curso_id in cursos:
      if cursos[curso_id]['formacao'] == formacao:
         resultado.append(cursos[curso_id])

   if not resultado:
      return { 'Erro': 'Curso nao localizado.' }
   
   return resultado

# Resosulacao prof -------------------------------------------

# # Path Parameter
@app.get("/cursos/{formacao}/prof")
async def get_cursos_automacao(formacao:str):
    cursos_automacao = [
        curso for curso in cursos.values() if curso["formacao"] == formacao
        ]
    return cursos_automacao

# Query Parameter
@app.get("/cursos/prof/")
async def get_cursos_por_formacao(formacao: str):
   cursos_por_formacao = [
      curso for curso in cursos.values() if curso["formacao"].lower() == formacao.lower()
   ]
   if not cursos_por_formacao:
      raise HTTPException(status_code=404, detail="Formação não encontrada")
   return cursos_por_formacao  