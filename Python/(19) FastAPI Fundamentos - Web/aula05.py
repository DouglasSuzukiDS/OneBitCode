# Aula05 - Entendendo o Pydantic
from pydantic import BaseModel, field_validator

'''user = {
   'nome': 'Fulano',
   'idade': 25,
   'email': 'fulano@email.com'
}

print(user)'''

class User(BaseModel):
   nome: str
   idade: int
   email: str

   @field_validator('email')
   @classmethod
   def validare_email(cls, value):
      if '@' not in value:
         raise ValueError('Email esta inválido')
      return value

user1 = User(
   nome='Fulano', 
   idade=25, 
   email='fulano@email.com'
)

user2 = User(
   nome='Sicrano', 
   idade=21, 
   email='sicrano@email.com'
)

print(user1)
print(user2)
