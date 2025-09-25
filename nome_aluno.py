nome_cadastrado = "João Silva"
tentativas_max = 6
tentativas = 0

# Pergunta ao usuário qual modo prefere
print("Escolha o modo de verificação:")
print("1. Digitar o nome completo")
print("2. Digitar letra por letra")
modo = input("Digite o número do modo (1 ou 2): ")

if modo == "1":
    # Modo 1: Digitar o nome completo
    while tentativas < tentativas_max:
        nome_digitado = input("Digite o nome do aluno: ")
        tentativas += 1
        
        if nome_digitado == nome_cadastrado:
            print(f"Parabéns! O nome digitado corresponde ao nome cadastrado em {tentativas} tentativa(s)!")
            break
        else:
            tentativas_restantes = tentativas_max - tentativas
            if tentativas_restantes > 0:
                print(f"Nome incorreto. Você tem {tentativas_restantes} tentativa(s) restante(s).")
            else:
                print("Você esgotou todas as tentativas. O nome correto era:", nome_cadastrado)

elif modo == "2":
    # Modo 2: Digitar letra por letra
    print(f"O nome tem {len(nome_cadastrado)} caracteres. Digite uma letra de cada vez.")
    while tentativas < tentativas_max:
        nome_digitado = ""
        for i in range(len(nome_cadastrado)):
            letra = input(f"Digite a {i+1}ª letra: ")
            nome_digitado += letra
        
        tentativas += 1
        
        if nome_digitado == nome_cadastrado:
            print(f"Parabéns! O nome digitado corresponde ao nome cadastrado em {tentativas} tentativa(s)!")
            break
        else:
            tentativas_restantes = tentativas_max - tentativas
            if tentativas_restantes > 0:
                print(f"Nome incorreto. Você tem {tentativas_restantes} tentativa(s) restante(s).")
                print("Tente novamente, letra por letra.")
            else:
                print("Você esgotou todas as tentativas. O nome correto era:", nome_cadastrado)
else:
    print("Modo inválido. Programa encerrado.")