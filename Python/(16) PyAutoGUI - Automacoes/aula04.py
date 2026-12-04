# Aula04 - Agendamento de tarefas
import time 
import schedule

def tarefa_executada():
   print("Tarefa executada!")

schedule.every(2).seconds.do(tarefa_executada) # A cada 2 segundos, a função tarefa_executada será chamada

schedule.every().monday.at("10:00").do(tarefa_executada) # Toda segunda-feira às 10:00, a função tarefa_executada será chamada

while True:
   schedule.run_pending() # Executa as tarefas agendadas
   time.sleep(1) # Aguarda 1 segundo antes de verificar novamente