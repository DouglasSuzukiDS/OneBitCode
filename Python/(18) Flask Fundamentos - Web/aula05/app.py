# Aula05 - Testando Novas Rotas e Integração com HTML

from flask import Flask, render_template

# Para rodar: flask --app app run --debug
app = Flask(__name__)

@app.route('/')
def principal():
   return render_template('index.html')

@app.route('/sobre')
def sobre():
   return render_template('sobre.html')