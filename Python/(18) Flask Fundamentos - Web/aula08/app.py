# Aula08 - Recuperando Valores em um Dicionário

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