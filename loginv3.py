import sqlcode
def menu():
    while True:
        try:
            escolha = int(input(
                "1 - Cadastrar\n"
                "2 - Logar\n"
                "3 - Sair\n"
            ))
            if escolha not in [1, 2, 3]:
                print("Escolha uma opção válida!")
                continue
        except ValueError:
            print("Digite apenas números!")
            continue
        if escolha == 1:
            sqlcode.salvardados()
        elif escolha == 2:
            sqlcode.loginuser()
        elif escolha == 3:
            break

menu()