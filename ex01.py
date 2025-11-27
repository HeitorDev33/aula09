def dividir(a, b):
    return a / b
print("---Calculadora de Divisão---")
numerador = float(input("Digite o numerador (1º número): "))
denominador = float(input("Digite o denominador (2º número): "))

if denominador == 0:
    print("Erro: Não é possivel dividir por zero.")
else:
    resultado = dividir(numerador, denominador)
    print(f"O resultado da divisão de {numerador} por {denominador} é {resultado}")