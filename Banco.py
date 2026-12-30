

menu = """

Escolha uma opção:

[d] - Depositar
[s] - Sacar
[e] - Extrato
[q] - Sair


"""

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMIT_SAQUES = 3


while True:

    opcao = input(menu)

    if opcao == "d":
        print("Depósito")
        valor_a_depositar = float(input("Digite o valor do depósito: "))
        if valor_a_depositar <= 0:
            print("Valor inválido para depósito.")
        else:
            saldo += valor_a_depositar
            extrato += f"Depósito: R$ {valor_a_depositar:.2f}\n"
        continue

    elif opcao == "s":
        print("Saque")
        valor_a_sacar = float(input("Digite o valor do saque: "))

        if numero_saques >= LIMIT_SAQUES:
            print("Limite de saques atingido.")
        elif valor_a_sacar > limite:
            print("Valor do saque excede o limite.")
        elif valor_a_sacar > saldo:
            print("Saldo insuficiente.")
        else:
            saldo -= valor_a_sacar
            extrato += f"Saque: R$ {valor_a_sacar:.2f}\n"
            numero_saques += 1
            print(f"Saque de R$ {valor_a_sacar:.2f} realizado com sucesso.")
        continue

    if opcao == "e":
        print(f"""
    Extrato bancário
-------------------------
    
{extrato if extrato else "Não foram realizadas movimentações."}
Saldo atual: R$ {saldo:.2f}
    
-------------------------
    \n
    """)
        

    elif opcao == "q":
        print("Saindo...")
        break

    else:
        print("Opção inválida.")