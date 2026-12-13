# Aula07 - Async e Await
import asyncio

def sum(a, b):
   return a + b

# print(sum(5, 7))

async def sum2(a, b):
   return a + b

async def print_sum(a, b):
   result = await sum2(a, b)
   print(f'Resultado e: {result}')

res = sum2(5, 7)
print(res)

# Event loop
evt_loop = asyncio.new_event_loop()
result = evt_loop.run_until_complete(res)
print(result)

evt_loop2 = asyncio.new_event_loop()
result = evt_loop2.run_until_complete(print_sum(20, 40))