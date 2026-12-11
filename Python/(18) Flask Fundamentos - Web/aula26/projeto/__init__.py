# Aula26 - Utilizando a Paginação

from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
# Para rodar: flask --app projeto run --debug
app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///livros.sqlite3'

db.init_app(app)

from projeto import routes