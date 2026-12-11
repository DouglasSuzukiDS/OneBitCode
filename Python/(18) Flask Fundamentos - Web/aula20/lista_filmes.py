import urllib.request
import json
import os
from dotenv import load_dotenv

load_dotenv()

TMDB_API_KEY = os.getenv('TMDB_API_KEY')

def resultado_filmes(tipo):
   if tipo == 'populares':
      url = f'https://api.themoviedb.org/3/discover/movie?sort_by=popularity.desc&api_key={TMDB_API_KEY}'
   elif tipo == 'animacao':
      url = f'https://api.themoviedb.org/3/discover/movie?certification_country=US&certification.lte=G&sort_by=popularity.desc&api_key={TMDB_API_KEY}'
   elif tipo == '2010':
      url = f'https://api.themoviedb.org/3/discover/movie?primary_release_year=2010&sort_by=vote_average.desc&api_key={TMDB_API_KEY}'

   resposta = urllib.request.urlopen(url)

   dados = resposta.read()

   dados_json = json.loads(dados)

   return dados_json['results']

# print(dados_json['results'])
# url = f'https://api.themoviedb.org/3/discover/movie?sort_by=popularity.desc&api_key={TMDB_API_KEY}'

# https://api.themoviedb.org/3/discover/movie?certification_country=US&certification.lte=G&sort_by=popularity.desc&api_key=

# https://api.themoviedb.org/3/discover/movie?primary_release_year=2010&sort_by=vote_average.desc&api_key=