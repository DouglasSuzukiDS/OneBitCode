from app import app
from db import db
from projeto.livro import Livro

# Para criar a tabela
with app.app_context():
   db.create_all()

   # Criacao do livro
   # livro1 = Livro(nome="Hábitos Atômicos",descricao="Livro muito bom", valor=40)
   livro1 = Livro(nome="Pai Rico, Pai Pobre",descricao="Livro muito bom", valor=50)
   db.session.add(livro1)
   db.session.commit()