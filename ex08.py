def buscar_nomes():
    alunos = {
        "Ana":8.5,
        "Bruno":7.0,
        "Carlos":9.2
    }
    try:
        nome = input("Nome: ").capitalize()
        nota = alunos[nome]
    except KeyError:
        print("Nome não encontrado!")
    else:
        print("O nome encontrado foi:",nome)
        print("A nota é:", nota)
    finally:
        print("Fim")
buscar_nomes()