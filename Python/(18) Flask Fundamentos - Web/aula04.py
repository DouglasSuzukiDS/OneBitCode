# Aula04 - Utilização do Flask
from flask import Flask

# Para rodar: flask --app app run --debug
app = Flask(__name__)

@app.route('/')
def principal():
   return '<h1>Hello World</h1>'