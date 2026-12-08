# Aula06 - Recuperando Valores em Variáveis

from flask import Flask, render_template

# Para rodar: flask --app app run --debug
app = Flask(__name__)

@app.route('/')
def principal():
   conteudo1 = 'Manipulacao de Dados'
   conteudo2 = 'Heranca e Templates'
   conteudo3 = 'Integracao de APIs'
   conteudo4 = 'Banco de Dados'

   # Enviando os dados para a pagina
   return render_template(
      'index.html',
      conteudo1=conteudo1,
      conteudo2=conteudo2,
      conteudo3=conteudo3,
      conteudo4=conteudo4
   )

@app.route('/sobre')
def sobre():
   return render_template('sobre.html')