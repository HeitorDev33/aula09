def dividir(a, b):
    try:
        resultado = a/b
    except ZeroDivisionError:
        print("Erro: Divisão por zero")
    else:
        print(f"Resultado da divisão: {resultado}")
    finally:
        print("Operação foi realizada com sucesso!")

print("Programa Principal")
num1 = float(input("Digite o numerador: "))
num2 = float(input("Digite o denominador: "))
dividir(num1, num2)

