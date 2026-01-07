import asyncio

def countdown():
    numbers = []
    # Your awesome code goes here
    valor = 100
    print (valor)
    while valor > 1:
        numbers.append(valor)
        valor = valor - 1
        print(valor)
    return numbers

numero=countdown()
print(numero)
