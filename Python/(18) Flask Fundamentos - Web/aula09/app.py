# Aula09 - Adicionando Dados a partir de uma Lista
from flask import Flask, render_template, request

# Para rodar: flask --app app run --debug
app = Flask(__name__)

conteudos = []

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

@app.route('/diario')
def diario():
   diario = {
      'Fulano': 5.5,
      'Beltrano': 6.0,
      'Teste': 7.0,
      'Sicrano': 8.5,
   }

   return render_template(
      'sobre.html', 
      diario=diario
   )