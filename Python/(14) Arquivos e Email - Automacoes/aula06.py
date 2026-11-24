# Aula06 - Manipulando datas
from datetime import date, datetime, timezone, timedelta
from zoneinfo import ZoneInfo

fuso_brasil = ZoneInfo('America/Sao_Paulo')
horario_brasilia = datetime.now(fuso_brasil)
print(f'Horario oficial de Brasilia: {horario_brasilia.strftime("%d/%m/%Y %H:%M:%S")}')

horario_ny = horario_brasilia.astimezone(ZoneInfo('America/New_York'))
print(f'Horario oficial de Nova York: {horario_ny.strftime("%d/%m/%Y %H:%M:%S %Z")}')

hoje = date.today()
dia_semana = date.weekday(hoje)
print(f'Data de hoje: {hoje}')
print(f'Dia da semana: {dia_semana}')

agora_local = datetime.now(timezone.utc)
print(f'Horario local: {agora_local}')

prazo_limite = datetime(2026, 12, 31, 23, 59, 59)
print(f'Prazo limite: {prazo_limite}')

data_formatada = agora_local.strftime('%d/%m/%Y %H:%M:%S')
print(f'Data formatada: {data_formatada}')

nome_arquivo = f'backup_{agora_local:%d_%m_%Y_%H%M%S}.zip'
print(f'Nome do arquivo: {nome_arquivo}')

data_api = '2026-11-23T23:24:05.132314+00:00'

datatime_data_api = datetime.fromisoformat(data_api)
print(f'Data da API: {datatime_data_api.day}')

data_formatada2 = '23/11/2026'
data_convertida = datetime.strptime(data_formatada2, '%d/%m/%Y')
print(f'Data convertida: {data_convertida.month}')

resultado = agora_local - datatime_data_api # Pode usar < ou > para comparar datas
print(f'Diferença entre datas: {resultado.days} dias e {resultado.seconds} segundos')

resultado2 = agora_local - timedelta(days=2, hours=2)
print(f'Prazo limite + 1 dia: {resultado2}')