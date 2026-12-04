'''
   Objetivo: 
      Ler uma lista simples de despesas em uma planilha Excel, calcular a soma dos valores e gerar um comprovante de 1 página em PDF com o valor final.

   Estrutura do Projeto:
      automacao_gastos/
      ├── main.py
      ├── gastos.xlsx       <- Planilha simples de entrada
      └── comprovante.pdf   <- PDF gerado pelo script

   Dados Iniciais (gastos.xlsx)
      https://docs.google.com/spreadsheets/d/1wUpKiQB5hgz4-qyM6VsfK6fuXMa-P_Yyi8e9eoRE5N0/edit?usp=sharing

      Item	Valor
      Internet	120.00
      Energia	250.00
      Água	80.00

   O que o Script Deve Fazer
      1. Processar a Planilha (openpyxl):
         Abrir o arquivo gastos.xlsx.
         Percorrer as linhas a partir da linha 2 e somar todos os valores da coluna B.
         Escrever na linha seguinte ao último registro:
         Coluna A: "Total"
         Coluna B: o valor total somado.
         Salvar as alterações na própria planilha.

      2. Gerar o Comprovante (fpdf2):
         Criar um arquivo PDF (comprovante.pdf).
         Adicionar:
         Um título: "Fechamento de Despesas".
         Uma frase informativa com o resultado:
         "O total de despesas apurado foi de: R$ <valor_somado>."
         Salvar o arquivo no mesmo diretório.
'''