# Aula07 - Recuperando Valores em uma Lista

from flask import Flask, render_template

# Para rodar: flask --app app run --debug
app = Flask(__name__)

@app.route('/')
def principal():
   conteudos = [
      'Manipulacao de Dados',
      'Heranca e Templates',
      'Integracao de APIs',
      'Banco de Dados'
   ]

   # Enviando os dados para a pagina
   return render_template(
      'index.html',
      conteudos=conteudos
   )

@app.route('/sobre')
def sobre():
   return render_template('sobre.html')