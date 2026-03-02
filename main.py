from generator import gerar_nove_digitos
from generator import calcular_digito
from formatter import formatar_cpf


print("Gerador de CPF")

cpf_gerado = gerar_nove_digitos()
cpf_nove_digitos = cpf_gerado[:9]
# i = 0

# PRIMEIRO DIGITO

primeiro_digito = calcular_digito(cpf_gerado)

# SEGUNDO DIGITO

# n = 0

cpf_com_primeiro_digito = cpf_nove_digitos + str(primeiro_digito)

segundo_digito = calcular_digito(cpf_com_primeiro_digito)

cpf_completo = cpf_gerado + str(primeiro_digito) + str(segundo_digito)

print(f"O CPF Gerado é: {formatar_cpf(cpf_completo)}")
