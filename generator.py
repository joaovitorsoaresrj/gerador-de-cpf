import random

def gerar_nove_digitos():
    return "".join(str(random.randint(0,9)) for _ in range(9))

def calcular_digito(cpf_parcial):
    soma = 0
    tamanho = len(cpf_parcial) + 1
    
    for digito in cpf_parcial:
        soma += int(digito)*tamanho
        tamanho -= 1

    digito = (soma*10) % 11
    return str(digito if digito <= 9 else 0)