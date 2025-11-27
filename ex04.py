def calcular_media():
    try:
        n1 = float(input("1 Nota: "))
        n2 = float(input("2 Nota: "))
        media = (n1+n2)/2

    except ValueError:
        print("Digite números válidos")
    except ZeroDivisionError:
        print("Não utilize zero")
    else:
        print(f"Média: {media}]")
    finally:
        print("Fim do programa")
calcular_media()