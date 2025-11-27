def ler_inteiro():
    try:
        numero = int(input("Digite um número: "))
    except ValueError:
        print("Digitar somente número inteiro")
    else:
        print(f"número digitado pelo usuário: {numero}")
    finally:
        print("Fim do programa")
        
ler_inteiro()