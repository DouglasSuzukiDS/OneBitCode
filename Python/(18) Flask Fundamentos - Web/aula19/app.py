# Aula19 - Utilizando Rotas Dinâmicas
from flask import Flask, render_template, request
from lista_filmes import resultado_filmes

# Para rodar: flask --app app run --debug
app = Flask(__name__)

conteudos = []
registros = []

@app.route('/', methods=['GET', 'POST'])
def principal():
   if request.method == 'POST':
      if request.form.get('conteudo'):
         conteudos.append(request.form.get('conteudo'))

   # Enviando os dados para a pagina
   return render_template(
      'index.html',
      conteudos=conteudos
   )

@app.route('/diario', methods=['GET', 'POST'])
def diario():
   if request.method == 'POST':
      if request.form.get('aluno') and request.form.get('nota'):
         aluno = request.form.get('aluno')
         nota = request.form.get('nota')

         registros.append({
            'aluno': aluno, 
            'nota': nota
         })

   return render_template(
      'sobre.html', 
      registros=registros
   )

@app.route('/filmes/<propriedade>', methods=['GET'])
def lista_filmes(propriedade):
   return render_template(
      'filmes.html',
      filmes=resultado_filmes(propriedade)
   )