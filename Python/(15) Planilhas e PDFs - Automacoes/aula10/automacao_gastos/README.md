# 💸 Automação de Gastos

Projeto desenvolvido como uma atividade proposta no curso de Python da [**OneBit Code**](https://onebitcode.com/). O script lê os lançamentos de despesas em `gastos.xlsx`, calcula o total e pode gerar um comprovante em PDF.

## ✨ Funcionalidades

- 📊 Lê os dados da planilha `gastos.xlsx`.
- 🧮 Calcula o total das despesas com a função `sum_total()` e atualiza a planilha.
- 🧾 Gera o comprovante `comprovante.pdf`, com uma tabela de lançamentos e o total, quando ativado.

## 📁 Arquivos do projeto

| Arquivo | Descrição |
| --- | --- |
| `main.py` | Rotinas para ler a planilha, calcular o total e gerar o PDF. |
| `gastos.xlsx` | Planilha de entrada com os lançamentos. |
| `comprovante.pdf` | Comprovante gerado pelo programa. |
| `requirements.txt` | Dependências Python do projeto. |

## ✅ Pré-requisitos

- Python instalado.
- Uma planilha `gastos.xlsx` no diretório do projeto, com os dados a partir da segunda linha:

| Mês de referência | Valor |
| --- | ---: |
| Janeiro | 120.00 |
| Fevereiro | 250.00 |

## 🚀 Como executar

Abra o terminal na pasta do projeto e instale as dependências:

```powershell
python -m pip install -r requirements.txt
```

Por padrão, a execução atualiza `gastos.xlsx` com o total das despesas:

```powershell
python main.py
```

## 🧮 Atualizar a planilha

No final de `main.py`, deixe a chamada de `sum_total()` descomentada e a chamada de `generate_receipt()` comentada:

```python
if __name__ == '__main__':
   sum_total()
   # generate_receipt()
```

Assim, ao executar `python main.py`, o total será registrado na última linha da planilha.

## 🧾 Gerar o comprovante

Para gerar o PDF, troque as chamadas no final de `main.py`: comente `sum_total()` e descomente `generate_receipt()`:

```python
if __name__ == '__main__':
   # sum_total()
   generate_receipt()
```

Execute `python main.py`; o arquivo `comprovante.pdf` será salvo na mesma pasta. O gerador considera que a última linha da planilha contém o total. Antes de executar `sum_total()` novamente, remova o total anterior para evitar somá-lo outra vez.

## 📦 Dependências

As versões utilizadas estão fixadas em [`requirements.txt`](requirements.txt), incluindo `openpyxl` para Excel e `fpdf2` para geração do PDF.
