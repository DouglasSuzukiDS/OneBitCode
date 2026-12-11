from app import app, db

class Livro(db.Model):
   id = db.Column(db.Integer, primary_key=True)
   nome = db.Column(db.String(50))
   descricao = db.Column(db.String(100))
   valor = db.Column(db.Integer)

   def __init__(self, nome, descricao, valor):
      self.nome = nome
      self.descricao = descricao
      self.valor = valor

# Para criar a tabela
with app.app_context():
   db.create_all()

   # Criacao do livro
   livro1 = Livro(nome="Hábitos Atômicos",descricao="Livro muito bom", valor=40)
   db.session.add(livro1)
   db.session.commit()